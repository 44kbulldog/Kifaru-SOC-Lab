# Line 1
$connections = Get-NetTCPConnection -State Established

# Line 3
foreach ($connection in $connections) {

    # Line 5
    $process = Get-Process -Id $connection.OwningProcess -ErrorAction SilentlyContinue

    # Line 7
    if ($process) {

        # Line 9
        if ($connection.RemoteAddress -notlike "192.168.56.*" -and
            $connection.RemoteAddress -ne "127.0.0.1") {

            # Line 12
            Write-Output "[ALERT] Process: $($process.ProcessName) | PID: $($connection.OwningProcess) | Remote IP: $($connection.RemoteAddress) | Remote Port: $($connection.RemotePort)"
        }
    }
}