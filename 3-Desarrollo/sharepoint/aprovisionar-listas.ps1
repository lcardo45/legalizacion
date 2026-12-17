<#
.SYNOPSIS
  Crea las listas PROPIAS de la solución en el sitio de SharePoint a partir de data-model.json.

.DESCRIPTION
  - Fuente única: 2-Arquitectura-y-HUs/04-analisis-solucion/data-model.json (no se duplican columnas aquí).
  - Idempotente: si la lista, la columna, la vista o la carpeta ya existen, no las vuelve a crear.
  - Por omisión SOLO SIMULA (imprime lo que haría). Para aplicar: -Aplicar.
  - No toca las listas reutilizadas (existente_en_sitio = true) salvo con -IncluirReutilizadas,
    pensado solo para un sitio de pruebas propio donde no existen.
  - Crea una carpeta por ciudad (D-22) en las listas con columna Ciudad requerida. Los permisos por
    carpeta se aplican después, cuando TI entregue los grupos por ciudad (permisos-por-ciudad.ps1).
  - Al final escribe listas.generado.json con el Id de cada lista para las variables nut_SRV_Lista*.

.EXAMPLE
  # 1) Simular
  pwsh -File 3-Desarrollo/sharepoint/aprovisionar-listas.ps1 -SitioUrl https://<tenant>.sharepoint.com/sites/<sitio> -ClientId <app-id>
  # 2) Aplicar
  pwsh -File 3-Desarrollo/sharepoint/aprovisionar-listas.ps1 -SitioUrl ... -ClientId ... -Aplicar
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string] $SitioUrl,
    [Parameter(Mandatory)] [string] $ClientId,          # registro de aplicación de la organización para PnP
    [string] $Tenant,
    [string] $DataModel = (Join-Path $PSScriptRoot '..\..\2-Arquitectura-y-HUs\04-analisis-solucion\data-model.json'),
    [string[]] $Listas,                                  # claves a procesar; vacío = todas las propias
    [switch] $IncluirReutilizadas,
    [switch] $SinCarpetas,
    [switch] $Conectar,                                  # simular comparando contra el sitio real
    [switch] $Aplicar
)

$ErrorActionPreference = 'Stop'
# Guarda de gobierno: estos scripts solo escriben en el sitio de DEV (nunca QA ni PRD).
if ($SitioUrl -match '(?i)(-qa|-prd|prod)') { throw "Solo DEV: $SitioUrl parece de QA o PRD." }
Write-Warning 'PnP.PowerShell es un proyecto de la comunidad sin SLA de Microsoft.'
$modelo = Get-Content -Raw -Encoding utf8 $DataModel | ConvertFrom-Json
$modo = if ($Aplicar) { 'APLICAR' } else { 'SIMULAR' }
Write-Host "== Aprovisionamiento ($modo) · data-model v$($modelo.version) · $SitioUrl" -ForegroundColor Cyan

function Paso([string] $texto, [scriptblock] $accion) {
    if ($Aplicar) { Write-Host "  + $texto"; & $accion } else { Write-Host "  (sim) $texto" -ForegroundColor DarkGray }
}

# Selección de listas
$objetivo = $modelo.listas | Where-Object {
    ($IncluirReutilizadas -or -not $_.existente_en_sitio) -and (-not $Listas -or $Listas -contains $_.clave)
}
$porClave = @{}; foreach ($l in $modelo.listas) { $porClave[$l.clave] = $l }
$urlLista = { param($l) 'Lists/' + (($l.titulo -replace '^LST - Servicios - ', '') -replace '[^A-Za-z0-9]', '') }

$conectado = $Aplicar -or $Conectar
if ($conectado) {
    $conectarArgs = @{ Url = $SitioUrl; ClientId = $ClientId; Interactive = $true }
    if ($Tenant) { $conectarArgs.Tenant = $Tenant }
    Connect-PnPOnline @conectarArgs
} else {
    Write-Host "  (sin conexión: se simula todo como si el sitio estuviera vacío; usa -Conectar para comparar con el sitio real)" -ForegroundColor DarkGray
    function Get-PnPList { $null }; function Get-PnPField { $null }; function Get-PnPView { $null }
}

# ---------------------------------------------------------------------------
# Fase 1: listas (todas primero, para poder resolver las búsquedas después)
# ---------------------------------------------------------------------------
foreach ($l in $objetivo) {
    $existe = Get-PnPList -Identity $l.titulo -ErrorAction SilentlyContinue
    if ($existe) { Write-Host "  = Lista ya existe: $($l.titulo)"; continue }
    Paso "Crear lista '$($l.titulo)' en $(& $urlLista $l)" {
        New-PnPList -Title $l.titulo -Url (& $urlLista $l) -Template GenericList -EnableVersioning -OnQuickLaunch:$false | Out-Null
        Set-PnPList -Identity $l.titulo -Description $l.descripcion.Substring(0, [Math]::Min(250, $l.descripcion.Length)) -EnableFolderCreation $true | Out-Null
        Set-PnPField -List $l.titulo -Identity Title -Values @{ Title = $l.titulo_columna_title } | Out-Null
    }
}

# ---------------------------------------------------------------------------
# Fase 2: columnas, índices, únicas, valores por omisión y formato
# ---------------------------------------------------------------------------
$mapaTipo = @{ Text = 'Text'; Note = 'Note'; Number = 'Number'; Currency = 'Currency'; DateTime = 'DateTime'; Boolean = 'Boolean'; Choice = 'Choice'; User = 'User' }

foreach ($l in $objetivo) {
    Write-Host "-- Columnas de $($l.titulo)" -ForegroundColor Cyan
    foreach ($c in $l.columnas) {
        $ya = if (Get-PnPList -Identity $l.titulo -ErrorAction SilentlyContinue) {
            Get-PnPField -List $l.titulo -Identity $c.interno -ErrorAction SilentlyContinue } else { $null }
        if ($ya) { Write-Host "  = $($c.interno)"; continue }

        if ($c.tipo -eq 'Lookup') {
            $destino = $porClave[$c.lista]
            Paso "Búsqueda $($c.interno) -> $($destino.titulo).$($c.campo)" {
                $idDestino = (Get-PnPList -Identity $destino.titulo).Id
                $indexada = if ($c.indexada) { 'TRUE' } else { 'FALSE' }
                $xml = "<Field Type='Lookup' DisplayName='$($c.titulo)' Name='$($c.interno)' StaticName='$($c.interno)' " +
                       "List='{$idDestino}' ShowField='$($c.campo)' Indexed='$indexada' />"
                Add-PnPFieldFromXml -List $l.titulo -FieldXml $xml | Out-Null
            }
            continue
        }

        Paso "$($c.tipo) $($c.interno) ('$($c.titulo)')$(if ($c.requerida) {' requerida'})$(if ($c.indexada) {' indexada'})$(if ($c.unica) {' única'})" {
            $args2 = @{ List = $l.titulo; DisplayName = $c.titulo; InternalName = $c.interno; Type = $mapaTipo[$c.tipo]; AddToDefaultView = $true }
            if ($c.requerida) { $args2.Required = $true }
            if ($c.tipo -eq 'Choice') { $args2.Choices = [string[]] $c.opciones }
            Add-PnPField @args2 | Out-Null

            $valores = @{}
            if ($c.indexada -or $c.unica) { $valores.Indexed = $true }
            if ($c.unica) { $valores.EnforceUniqueValues = $true }
            if ($null -ne $c.defecto) { $valores.DefaultValue = [string] $c.defecto }
            if ($c.tipo -eq 'Currency') { $valores.CurrencyLocaleId = 9226 }   # es-CO
            if ($valores.Count) { Set-PnPField -List $l.titulo -Identity $c.interno -Values $valores | Out-Null }

            if ($c.formato) {
                $ruta = Join-Path $PSScriptRoot "formatos\$($c.formato)"
                if (Test-Path $ruta) { Set-PnPField -List $l.titulo -Identity $c.interno -Values @{ CustomFormatter = (Get-Content -Raw $ruta) } | Out-Null }
            }
        }
    }

    # Auxiliares: documento solo dígitos (D-13, CA-12.5). [VERIFICAR en DEV] fórmula de validación de columna.
    if ($l.clave -eq 'auxiliares') {
        Paso "Validación de columna Documento (solo dígitos)" {
            $formula = '=AND(LEN([Documento])>=5,ISNUMBER(VALUE([Documento])),ISERROR(FIND(".",[Documento])),ISERROR(FIND(",",[Documento])),ISERROR(FIND("-",[Documento])),ISERROR(FIND("+",[Documento])),ISERROR(FIND(" ",[Documento])))'
            Set-PnPField -List $l.titulo -Identity Documento -Values @{ ValidationFormula = $formula; ValidationMessage = 'El documento debe tener solo dígitos (sin puntos, comas ni espacios).' } | Out-Null
        }
    }

    # Vistas
    foreach ($v in $l.vistas) {
        $yaVista = if (Get-PnPList -Identity $l.titulo -ErrorAction SilentlyContinue) { Get-PnPView -List $l.titulo -Identity $v.nombre -ErrorAction SilentlyContinue } else { $null }
        if ($yaVista) { Write-Host "  = Vista $($v.nombre)"; continue }
        Paso "Vista '$($v.nombre)'$(if ($v.predeterminada) {' (predeterminada)'})" {
            Add-PnPView -List $l.titulo -Title $v.nombre -Fields ([string[]] $v.campos) -Query $v.caml -SetAsDefault:([bool] $v.predeterminada) -RowLimit 100 | Out-Null
        }
    }

    # Carpetas por ciudad (D-22)
    $colCiudad = $l.columnas | Where-Object { $_.interno -eq 'Ciudad' -and $_.requerida }
    if ($colCiudad -and -not $SinCarpetas) {
        foreach ($ciudad in $colCiudad.opciones) {
            Paso "Carpeta '$ciudad'" {
                $carpeta = Get-PnPFolder -Url "$(& $urlLista $l)/$ciudad" -ErrorAction SilentlyContinue
                if (-not $carpeta) { Add-PnPFolder -Name $ciudad -Folder (& $urlLista $l) | Out-Null }
            }
        }
    }
}

# ---------------------------------------------------------------------------
# Salida: Id de listas para las variables de entorno
# ---------------------------------------------------------------------------
if ($Aplicar) {
    $salida = [ordered]@{ sitio = $SitioUrl; fecha = (Get-Date -Format s); listas = [ordered]@{} }
    foreach ($l in $modelo.listas) {
        $x = Get-PnPList -Identity $l.titulo -ErrorAction SilentlyContinue
        if ($x) { $salida.listas[$l.variable_entorno] = @{ titulo = $l.titulo; id = $x.Id.Guid } }
    }
    $archivo = Join-Path $PSScriptRoot 'listas.generado.json'
    $salida | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 $archivo
    Write-Host "Ids de listas en $archivo (no contiene secretos; no lo subas si el repo es público)." -ForegroundColor Green
} else {
    Write-Host "Simulación terminada. Revisa y vuelve a ejecutar con -Aplicar." -ForegroundColor Yellow
}
