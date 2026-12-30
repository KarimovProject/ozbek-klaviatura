param([ValidateSet('Ornatish','Ochirish')][string]$Amal='Ornatish',[switch]$Admin)
$ErrorActionPreference='Stop'
$dll='kbduzyan.dll'; $til='uz-Latn-UZ'; $lang='0443'
$root='HKLM:\SYSTEM\CurrentControlSet\Control\Keyboard Layouts'
$sys=Join-Path $env:WINDIR "System32\$dll"
$nom=[char]0xD6+'zbek (yangi alifbo)'
$hash=(Get-Content (Join-Path $PSScriptRoot 'kbduzyan.sha256')).Trim()

# Faqat bizning faylimizga tegishli yozuvni topadi
function Find-Layout { Get-ChildItem $root | Where-Object { $_.GetValue('Layout File') -eq $dll } | Select-Object -First 1 }

if($Admin){
  try{
    if($Amal -eq 'Ornatish'){
      $src=Join-Path $PSScriptRoot $dll
      if((Get-FileHash $src -Algorithm SHA256).Hash -ne $hash){ throw "Fayl buzilgan: $dll" }
      if(-not (Test-Path $sys) -or (Get-FileHash $sys -Algorithm SHA256).Hash -ne $hash){ Copy-Item $src $sys -Force }
      if((Get-FileHash $sys -Algorithm SHA256).Hash -ne $hash){ throw 'Nusxalangan fayl mos kelmadi' }
      if(-not (Find-Layout)){
        $all=Get-ChildItem $root
        $n=0; while($all.PSChildName -contains ('a{0:x3}{1}' -f $n,$lang)){ $n++ }
        $ids=@($all | ForEach-Object { $_.GetValue('Layout Id') } | Where-Object { $_ } | ForEach-Object { [Convert]::ToInt32($_,16) })
        $id=0xC0; while($ids -contains $id){ $id++ }
        $k=Join-Path $root ('a{0:x3}{1}' -f $n,$lang)
        New-Item $k | Out-Null
        New-ItemProperty $k 'Layout Text' -Value $nom | Out-Null
        New-ItemProperty $k 'Layout Id' -Value ('{0:x4}' -f $id) | Out-Null
        New-ItemProperty $k 'Layout File' -Value $dll | Out-Null
      }
    } else {
      $l=Find-Layout; if($l){ Remove-Item $l.PSPath -Recurse }
      if(Test-Path $sys){
        try{ Remove-Item $sys -Force }catch{ Write-Host "$sys hozir band. Kompyuterni qayta yoqib, shu skriptni yana ishga tushiring."; Read-Host 'Enter' }
      }
    }
    exit 0
  }catch{ Write-Host "XATO: $_" -ForegroundColor Red; Read-Host 'Enter'; exit 1 }
}

function Invoke-Admin {
  $p=Start-Process "$env:WINDIR\System32\WindowsPowerShell\v1.0\powershell.exe" -Verb RunAs -Wait -PassThru -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`" -Amal $Amal -Admin"
  if($p.ExitCode -ne 0){ throw "Administrator bosqichi bajarilmadi" }
}
try{
  if(-not [Environment]::Is64BitOperatingSystem -or $env:PROCESSOR_ARCHITECTURE -ne 'AMD64'){ throw 'Faqat 64-bitli (x64) Windows uchun' }
  if($Amal -eq 'Ornatish'){
    Invoke-Admin
    $l=Find-Layout; if(-not $l){ throw 'Ro''yxatda klaviatura topilmadi' }
    $tip="${lang}:$($l.PSChildName.ToUpper())"
    $list=Get-WinUserLanguageList
    $u=$list | Where-Object { $_.LanguageTag -eq $til } | Select-Object -First 1
    if($u){ if($u.InputMethodTips -notcontains $tip){ $u.InputMethodTips.Add($tip) } }
    else{ $u=(New-WinUserLanguageList $til)[0]; $u.InputMethodTips.Clear(); $u.InputMethodTips.Add($tip); $list.Add($u) }
    Set-WinUserLanguageList $list -Force
    Write-Host "Tayyor. Win + Bo'sh joy bilan '$nom' ni tanlang. Chiqmasa, Windows'dan chiqib qayta kiring." -ForegroundColor Green
  } else {
    $l=Find-Layout
    if($l){
      $tip="${lang}:$($l.PSChildName)"
      $list=Get-WinUserLanguageList
      $u=$list | Where-Object { $_.LanguageTag -eq $til } | Select-Object -First 1
      if($u){
        $t=@($u.InputMethodTips | Where-Object { $_ -eq $tip }); foreach($x in $t){ [void]$u.InputMethodTips.Remove($x) }
        if($u.InputMethodTips.Count -eq 0 -and $list.Count -gt 1){ [void]$list.Remove($u) }
        Set-WinUserLanguageList $list -Force
      }
    }
    Invoke-Admin
    Write-Host "Klaviatura o'chirildi." -ForegroundColor Green
  }
}catch{ Write-Host "XATO: $_" -ForegroundColor Red }
Read-Host 'Yopish uchun Enter bosing'
