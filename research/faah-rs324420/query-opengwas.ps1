$ErrorActionPreference = 'Stop'
# Legacy OpenGWAS API; migration scheduled for March 2027.
# Set OPENGWAS_JWT locally before running. Never commit or print it.
if (-not $env:OPENGWAS_JWT) { throw 'Set OPENGWAS_JWT locally first.' }
$headers = @{ Authorization = "Bearer $env:OPENGWAS_JWT" }
$base = 'https://api.opengwas.io/api'
$meta = Invoke-RestMethod -Method Post -Uri "$base/gwasinfo" -Headers $headers -ContentType 'application/json' -Body (@{id=@('prot-a-208')} | ConvertTo-Json -Compress)
ConvertTo-Json -InputObject $meta -Depth 20 | Set-Content -Encoding UTF8 'opengwas-metadata.json'
# Inspect metadata to verify AZGP1 identity before interpreting results.
$body = @{id=@('prot-a-208'); variant=@('rs324420','rs61381915'); proxies=0} | ConvertTo-Json -Compress
$result = Invoke-RestMethod -Method Post -Uri "$base/associations" -Headers $headers -ContentType 'application/json' -Body $body
ConvertTo-Json -InputObject $result -Depth 20 | Set-Content -Encoding UTF8 'opengwas-exact-associations.json'
Write-Host 'Saved raw API responses. Verify assay, alleles, units and variant identity; missing rows are not null effects.'
