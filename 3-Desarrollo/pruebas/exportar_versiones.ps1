# Exporta (solo lectura) las versiones de uno o más manifiestos de «LST - Servicios - Legalizaciones» a JSON.
# Lo usa verificar_hu06.py. Sitio y registro de aplicación desde config/DEV.json (nada literal).
# Uso: pwsh -File exportar_versiones.ps1 -Iniciativa <carpeta> -Manifiestos 730205161,730205162 -Salida <archivo.json>
param(
    [Parameter(Mandatory)] [string] $Iniciativa,
    [Parameter(Mandatory)] [string[]] $Manifiestos,
    [Parameter(Mandatory)] [string] $Salida,
    [string] $PoliticaRegistroApp   # gobierno-nutresa/policy/registro-app-sharepoint.json del plugin (si DEV.json lo deja vacío)
)
$ErrorActionPreference = 'Stop'
$cfg = Get-Content (Join-Path $Iniciativa 'config/DEV.json') -Raw | ConvertFrom-Json
$clientId, $tenant = $cfg.pnp_client_id, $cfg.pnp_tenant
if (-not $clientId -and $PoliticaRegistroApp) {
    $reg = Get-Content $PoliticaRegistroApp -Raw | ConvertFrom-Json
    $clientId, $tenant = $reg.client_id, $reg.tenant_id
}
Import-Module PnP.PowerShell
Connect-PnPOnline -Url $cfg.sitio_sharepoint_dev -ClientId $clientId -Tenant $tenant -Interactive -PersistLogin
$campos = 'ID', 'Title', 'Manifiesto', 'Version', 'RegistroOrigen', 'RegistroAnterior', 'Vigente', 'PosibleDuplicado',
          'Estado', 'ComentarioAuditor', 'FechaValidacion', 'FueraTolerancia', 'ResultadoContado', 'DiferenciaContado', 'IdOrigen', 'Created'
# Lista de DEV con datos sintéticos (pocos cientos de filas): se lee completa y se filtra aquí
$todas = Get-PnPListItem -List 'LST - Servicios - Legalizaciones' -PageSize 500
$Manifiestos = $Manifiestos | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() }  # pwsh -File pasa «a,b» como un solo texto
$filas = foreach ($m in $Manifiestos) {
    foreach ($i in ($todas | Where-Object { [string]$_['Manifiesto'] -eq $m } | Sort-Object Id)) {
        $o = [ordered]@{}
        foreach ($c in $campos) { $o[$c] = $i.FieldValues[$c] }
        [pscustomobject]$o
    }
}
ConvertTo-Json -InputObject @($filas) -Depth 4 | Set-Content -Path $Salida -Encoding utf8
"Exportadas $(@($filas).Count) versiones de $($Manifiestos -join ', ')"
