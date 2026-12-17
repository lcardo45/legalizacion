<#
.SYNOPSIS
  Grupos de auditores de control por ciudad y nacional (HU-07, HU-08, HU-19; D-22, D-32). Hija 15, 2026-12-15.

.DESCRIPTION
  Idempotente. Usa la sesión de PnP ya abierta (Connect-PnPOnline ... -Interactive -PersistLogin).
  Por cada ciudad de -Ciudades (valor de nut_SRV_CiudadesHabilitadas):
    1. Crea el grupo de SharePoint «Auditores - <Ciudad>» (solo sus miembros ven la membresía).
    2. Rompe la herencia de la carpeta <Ciudad> de Legalizaciones y de Legalizacion Lineas COPIANDO los permisos
       actuales (no quita accesos) y da Lectura al grupo: el auditor solo lee su ciudad y los comprobantes
       (adjuntos de las líneas) heredan esos permisos (CA-07.10, CA-19.8).
  Grupo nacional (-GrupoNacional = valor de nut_SRV_GrupoAuditores): Lectura en las dos listas completas.
  Todos los grupos: Lectura en Causales y Clientes (motivos y razón social), rompiendo herencia con copia.
  Los auditores solo LEEN: el dictamen lo escribe «Flow - Servicios - Dictaminar Legalizacion» (RG-19.1).

  Los correos NO van al repositorio: -Miembros recibe un archivo JSON fuera del repo, {"Cali": ["correo"], "Nacional": []}.

.EXAMPLE
  pwsh -File 3-Desarrollo/sharepoint/permisos-auditores.ps1 -Ciudades "Cali;Medellín" -GrupoNacional "SRV Legalización Auditores DEV" -Miembros <fuera-del-repo>/auditores.json [-Aplicar]
#>
param(
  [Parameter(Mandatory)] [string] $Ciudades,
  [Parameter(Mandatory)] [string] $GrupoNacional,
  [string] $Miembros = "",
  [string] $Salida = "",
  [switch] $Aplicar
)
$ErrorActionPreference = "Stop"
$prefijo = "Auditores - "
$listasCiudad = @("LST - Servicios - Legalizaciones", "LST - Servicios - Legalizacion Lineas")
$listasCatalogo = @("LST - Servicios - Causales", "LST - Servicios - Clientes")
$ciudadesLista = $Ciudades -split ";" | ForEach-Object { $_.Trim() } | Where-Object { $_ }
$asignaciones = if ($Miembros) { Get-Content $Miembros -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable } else { @{} }
$log = [System.Collections.Generic.List[object]]::new()
# Rol integrado de lectura por su Id (constante de la plataforma; el nombre cambia con el idioma del sitio)
$rolLectura = (Get-PnPRoleDefinition | Where-Object { $_.Id -eq 1073741826 }).Name
function Anotar($paso, $estado) { $log.Add([pscustomobject]@{ paso = $paso; estado = $estado }); Write-Host "$estado · $paso" }

function Asegurar-Grupo($nombre) {
  $g = Get-PnPGroup -Identity $nombre -ErrorAction SilentlyContinue
  if ($g) { Anotar "Grupo $nombre (Id $($g.Id))" "existe"; return $g }
  if (-not $Aplicar) { Anotar "Crear grupo $nombre" "simulado"; return $null }
  $g = New-PnPGroup -Title $nombre -Description "Auditores de control de legalizaciones (SD-2026-0015)"
  Set-PnPGroup -Identity $nombre -OnlyAllowMembersViewMembership $true
  Anotar "Crear grupo $nombre (Id $($g.Id))" "hecho"; return $g
}

function Dar-Lectura($objetoDesc, [scriptblock] $romper, [scriptblock] $asignar) {
  if (-not $Aplicar) { Anotar "Lectura en $objetoDesc" "simulado"; return }
  & $romper; & $asignar; Anotar "Lectura en $objetoDesc" "hecho"
}

function Agregar-Miembros($grupo, $correos) {
  foreach ($c in @($correos)) {
    if (-not $c) { continue }
    if (-not $Aplicar) { Anotar "Agregar miembro a $($grupo.Title)" "simulado"; continue }
    Add-PnPGroupMember -Group $grupo.Title -LoginName $c
    Anotar "Agregar miembro a $($grupo.Title)" "hecho"
  }
}

# Grupo nacional (primero: las carpetas copian los permisos de la lista al romper la herencia)
$gn = Asegurar-Grupo $GrupoNacional
foreach ($t in $listasCiudad) {
  Dar-Lectura "$t (nacional) para $GrupoNacional" {
    $l = Get-PnPList $t -Includes HasUniqueRoleAssignments
    if (-not $l.HasUniqueRoleAssignments) { Set-PnPList -Identity $t -BreakRoleInheritance -CopyRoleAssignments | Out-Null }
  } { Set-PnPListPermission -Identity $t -Group $GrupoNacional -AddRole $rolLectura }
}
if ($gn -and $asignaciones.ContainsKey("Nacional")) { Agregar-Miembros $gn $asignaciones["Nacional"] }

# Grupos por ciudad
foreach ($ciudad in $ciudadesLista) {
  $nombre = "$prefijo$ciudad"
  $g = Asegurar-Grupo $nombre
  foreach ($t in $listasCiudad) {
    $l = Get-PnPList $t -Includes RootFolder
    $url = "$($l.RootFolder.ServerRelativeUrl)/$ciudad"
    Dar-Lectura "$t/$ciudad para $nombre" {
      $f = Get-PnPFolder -Url $url -Includes ListItemAllFields.HasUniqueRoleAssignments
      if (-not $f.ListItemAllFields.HasUniqueRoleAssignments) { $f.ListItemAllFields.BreakRoleInheritance($true, $false); Invoke-PnPQuery }
    } { Set-PnPFolderPermission -List $t -Identity $url -Group $nombre -AddRole $rolLectura }
  }
  if ($g -and $asignaciones.ContainsKey($ciudad)) { Agregar-Miembros $g $asignaciones[$ciudad] }
}

# Catálogos de lectura para todos los grupos de auditores
foreach ($t in $listasCatalogo) {
  foreach ($nombre in @($ciudadesLista | ForEach-Object { "$prefijo$_" }) + $GrupoNacional) {
    Dar-Lectura "$t para $nombre" {
      $l = Get-PnPList $t -Includes HasUniqueRoleAssignments
      if (-not $l.HasUniqueRoleAssignments) { Set-PnPList -Identity $t -BreakRoleInheritance -CopyRoleAssignments | Out-Null }
    } { Set-PnPListPermission -Identity $t -Group $nombre -AddRole $rolLectura }
  }
}
if ($Salida) { $log | ConvertTo-Json -Depth 3 | Set-Content $Salida -Encoding utf8 }
