<powershell>
# Installs Apache HTTP Server on a Windows Server EC2 instance.
# Log: C:\ProgramData\Amazon\EC2Launch\log\agent.log (EC2Launch v2)
$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$WebClient = New-Object System.Net.WebClient

# Visual C++ Redistributable, required by the Apache Lounge VS18 build
$vcPath = "C:\vc_redist.x64.exe"
$WebClient.DownloadFile("https://aka.ms/vc14/vc_redist.x64.exe", $vcPath)
Start-Process -FilePath $vcPath -ArgumentList "/install /quiet /norestart" -Wait
Remove-Item -Path $vcPath

# Apache: check https://www.apachelounge.com/download/ for the current file name
$downloadUrl = "https://www.apachelounge.com/download/VS18/binaries/httpd-2.4.72-261209-Win64-VS18.zip"
$zipPath = "C:\apache.zip"
$WebClient.DownloadFile($downloadUrl, $zipPath)
Expand-Archive -Path $zipPath -DestinationPath "C:\" -Force
Remove-Item -Path $zipPath

# Install and start the Windows service
Start-Process -FilePath "C:\Apache24\bin\httpd.exe" -ArgumentList "-k install -d C:\Apache24" -Wait
Start-Service -Name "Apache2.4"

# Open port 80 in Windows Firewall (the security group must allow it too)
New-NetFirewallRule -DisplayName "Apache HTTP 80" -Direction Inbound -Protocol TCP -LocalPort 80 -Action Allow
</powershell>