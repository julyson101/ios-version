from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

def show_version(device):
    """
    Connects to a device and retrieves IOS version
    """
    print(f"Connecting to {device['name']} ({device['host']})")

    try:
        connection = ConnectHandler(
                device_type=device["device_type"],
                host=device["host"],
                username=device["username"],
                password=device["password"],
        )

        output = connection.send_command("show version")
        connection.disconnect()

        return output

    except NetmikoTimeoutException:
        return f"[TIMEOUT] Unable to connect to {device['name']} ({device['host']})"

    except NetmikoAuthenticationException:
        return f"[TIMEOUT] Invalid credentials for {device['name']} ({device['host']})"

    except Exception as e:
        return f"[ERROR] {device['name']} ({device['host']}): {str(e)}"
    


