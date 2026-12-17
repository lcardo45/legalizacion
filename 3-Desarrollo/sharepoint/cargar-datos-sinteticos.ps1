<#
.SYNOPSIS
  Carga los datos SINTÉTICOS de prueba (nunca datos reales en DEV) en las listas propias.
  Cada fila va a la carpeta de su ciudad (D-22). Idempotente por Title.
.EXAMPLE
  pwsh -File 3-Desarrollo/sharepoint/cargar-datos-sinteticos.ps1 -SitioUrl ... -ClientId ... [-Aplicar]
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string] $SitioUrl,
    [Parameter(Mandatory)] [string] $ClientId,
    [string] $Tenant,
    [switch] $Aplicar
)
$ErrorActionPreference = 'Stop'
# Guarda de gobierno: estos scripts solo escriben en el sitio de DEV (nunca QA ni PRD).
if ($SitioUrl -match '(?i)(-qa|-prd|prod)') { throw "Solo DEV: $SitioUrl parece de QA o PRD." }
Write-Warning 'PnP.PowerShell es un proyecto de la comunidad sin SLA de Microsoft.'
$cargas = @(
    @{ Lista = 'LST - Servicios - Auxiliares'; Url = 'Lists/Auxiliares'; Csv = 'auxiliares.csv'; Carpetas = $true },
    @{ Lista = 'LST - Servicios - Manifiestos'; Url = 'Lists/Manifiestos'; Csv = 'manifiestos.csv'; Carpetas = $false }
)
if ($Aplicar) {
    $a = @{ Url = $SitioUrl; ClientId = $ClientId; Interactive = $true }; if ($Tenant) { $a.Tenant = $Tenant }
    Connect-PnPOnline @a
}
foreach ($c in $cargas) {
    $filas = Import-Csv -Encoding utf8 (Join-Path $PSScriptRoot "datos-sinteticos\$($c.Csv)")
    Write-Host "-- $($c.Lista): $($filas.Count) filas" -ForegroundColor Cyan
    foreach ($f in $filas) {
        $valores = @{}
        foreach ($p in $f.PSObject.Properties) {
            $valores[$p.Name] = switch -Regex ($p.Value) { '^(0|1)$' { if ($p.Name -in 'Activo','Legalizado') { [bool][int]$p.Value } else { $p.Value } } default { $p.Value } }
        }
        if (-not $Aplicar) { Write-Host "  (sim) $($f.Title)"; continue }
        $ya = Get-PnPListItem -List $c.Lista -Query "<View Scope='RecursiveAll'><Query><Where><Eq><FieldRef Name='Title'/><Value Type='Text'>$($f.Title)</Value></Eq></Where></Query></View>"
        if ($ya) { Write-Host "  = $($f.Title)"; continue }
        $args2 = @{ List = $c.Lista; Values = $valores }
        if ($c.Carpetas) { $args2.Folder = $f.Ciudad }
        Add-PnPListItem @args2 | Out-Null
        Write-Host "  + $($f.Title)"
    }
}
