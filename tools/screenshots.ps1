<#
  Visual QA screenshots (design-system.md §12). Captures desktop (1440px) and a TRUE mobile
  viewport (390px, via an iframe wrapper - headless Edge/Chrome won't render narrower than ~500px).
  Output: screenshots/  (outside the published site folder; safe to delete)

  Usage:
    powershell -File tools/screenshots.ps1                                  # homepage + 3 pillars
    powershell -File tools/screenshots.ps1 -Pages home, trail-cutting-gastonia-nc, privacy-policy
    powershell -File tools/screenshots.ps1 -All                             # every built page
    powershell -File tools/screenshots.ps1 -All -Full                       # extra-tall captures (long pillars on mobile)
  Menu states:  add "?mega=1" or "?drawer=1" to a page slug, e.g. -Pages "land-clearing-gastonia-nc/?mega=1"

  Default heights (14000 desktop / 24000 mobile) reach the photo band, FAQ, CTA and footer on
  the core pillars (~13000px desktop / ~22500px mobile); -Full raises them to 18000 / 32000. The 404 page is captured over http://127.0.0.1
  on a NESTED missing URL (tools/devserver.py mimics Cloudflare Pages), so any non-root-relative
  asset path shows up as an unstyled page instead of being hidden by file:/// URLs.
#>
param(
  [string[]]$Pages = @("home", "land-clearing-gastonia-nc", "forestry-mulching-gastonia-nc", "brush-clearing-gastonia-nc"),
  [switch]$All,
  [switch]$Full,
  [int]$DesktopHeight = 14000,
  [int]$MobileHeight = 24000,
  [int]$Port = 8765
)
if ($Full) {
  if (-not $PSBoundParameters.ContainsKey('DesktopHeight')) { $DesktopHeight = 18000 }
  if (-not $PSBoundParameters.ContainsKey('MobileHeight')) { $MobileHeight = 32000 }
}
$root = Split-Path -Parent $PSScriptRoot
$site = Join-Path $root "gastonia-land-clearing"
$out = Join-Path $root "screenshots"
New-Item -ItemType Directory -Force $out | Out-Null

$browser = @(
  "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
  "C:\Program Files\Microsoft\Edge\Application\msedge.exe",
  "C:\Program Files\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) { throw "Edge or Chrome not found." }

if ($All) {
  $Pages = @("home", "404.html") + (Get-ChildItem $site -Directory | Where-Object { Test-Path (Join-Path $_.FullName "index.html") } | ForEach-Object { $_.Name })
}

# Local server for the 404 page (only started if a 404 capture is requested)
$server = $null
if ($Pages | Where-Object { ($_ -split '\?', 2)[0].Trim('/') -in @("404.html", "404") }) {
  $server = Start-Process python -ArgumentList @((Join-Path $PSScriptRoot "devserver.py"), $Port) -WindowStyle Hidden -PassThru
  Start-Sleep -Seconds 2
}

try {
  $siteUrl = "file:///" + ($site -replace '\\', '/')
  foreach ($p in $Pages) {
    $query = ""
    if ($p -match '\?') { $query = "?" + ($p -split '\?', 2)[1]; $p = ($p -split '\?', 2)[0] }
    $p = $p.Trim('/'); if ($p -eq "home") { $p = "" }
    if ($p -eq "404.html" -or $p -eq "404") {
      $url = "http://127.0.0.1:$Port/missing-page/nested/path/$query"
      $name = "404"
    } else {
      $url = if ($p) { "$siteUrl/$p/index.html$query" } else { "$siteUrl/index.html$query" }
      $name = if ($p) { $p } else { "home" }
    }
    if ($query) { $name += "_" + ($query.TrimStart('?') -replace '[^\w]', '-') }

    & $browser --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=5000 `
      --screenshot="$out\$name-desktop.png" --window-size="1440,$DesktopHeight" $url 2>$null | Out-Null

    $wrap = Join-Path $out "_m-$name.html"
    if ($url.StartsWith("http")) {
      # Same-origin wrapper served by devserver.py so virtual time also drives the iframe
      $path = $url.Substring("http://127.0.0.1:$Port".Length)
      $wrapUrl = "http://127.0.0.1:$Port/__mobile?h=$MobileHeight&src=" + [uri]::EscapeDataString($path)
    } else {
      Set-Content $wrap "<body style='margin:0'><iframe src='$url' style='border:0;width:390px;height:${MobileHeight}px'></iframe></body>"
      $wrapUrl = "file:///" + ($wrap -replace '\\', '/')
    }
    & $browser --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=5000 `
      --screenshot="$out\$name-mobile.png" --window-size="390,$MobileHeight" $wrapUrl 2>$null | Out-Null
  }
  Start-Sleep -Seconds 3
} finally {
  if ($server -and -not $server.HasExited) { Stop-Process -Id $server.Id -Force }
}
Get-ChildItem $out -Filter *.html | Remove-Item
Get-ChildItem $out -Filter *.png | Sort-Object Name | Select-Object Name, Length
