#!/usr/bin/env python3
# USMAN ANONYMOUS HACKERS - Public IP Information Tool
# Educational use: shows the public IP of the internet connection running this script.

import json
import urllib.request
import urllib.error

GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

def main():
    print(GREEN + r"""
========================================
       USMAN ANONYMOUS HACKERS
             IP TOOL v1.0
========================================
""" + RESET)

    print(CYAN + "[+] Checking this internet connection's public IP..." + RESET)

    try:
        request = urllib.request.Request(
            "https://ipwho.is/",
            headers={"User-Agent": "USMAN-ANONYMOUS-HACKERS/1.0"}
        )
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        if not data.get("success", False):
            print(RED + "[-] Could not retrieve IP information." + RESET)
            print("Reason:", data.get("message", "Unknown error"))
            return

        connection = data.get("connection") or {}
        timezone = data.get("timezone") or {}

        print(CYAN + "\n[+] PUBLIC IP INFORMATION\n" + RESET)
        print("IP Address :", data.get("ip", "Unknown"))
        print("IP Type    :", data.get("type", "Unknown"))
        print("Country    :", data.get("country", "Unknown"))
        print("Region     :", data.get("region", "Unknown"))
        print("City       :", data.get("city", "Unknown"))
        print("ISP        :", connection.get("isp", "Unknown"))
        print("Timezone   :", timezone.get("id", "Unknown"))

        print(GREEN + "\n[+] LOOKUP COMPLETED" + RESET)

    except urllib.error.URLError as error:
        print(RED + "\n[!] Network error: " + str(error) + RESET)
        print("Check your internet connection and try again.")
    except json.JSONDecodeError:
        print(RED + "\n[!] The IP information service returned an invalid response." + RESET)
    except Exception as error:
        print(RED + "\n[!] Error: " + str(error) + RESET)

    print(GREEN + "\nUSMAN ANONYMOUS HACKERS | Made in Pakistan" + RESET)

if __name__ == "__main__":
    main()
