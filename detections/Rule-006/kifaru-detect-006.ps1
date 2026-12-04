# Line 1
$connections = Get-NetTCPConnection -State Established

# Line 3
foreach ($connection in $connections) {

    # Line 5
    if ($connection.RemoteAddress -notlike "192.168.56.*" -and
        $connection.RemoteAddress -ne "127.0.0.1") {

        # Line 8
        Write-Output "[ALERT] External connection detected: $($connection.LocalAddress):$($connection.LocalPort) -> $($connection.RemoteAddress):$($connection.RemotePort)"
    }
}