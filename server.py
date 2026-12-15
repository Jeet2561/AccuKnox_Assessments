from fastmcp import FastMCP
import asyncio,httpx,os
from dotenv import load_dotenv
from ipaddress import ip_address

mcp = FastMCP("Demo_Cyber_MCPServer")

load_dotenv()

api_key = os.getenv('AbuseIPDB')

@mcp.tool()
def validate_ipaddress(ipaddress: str) -> dict:
    """
    Validate an IPv4 or IPv6 address and return
    its classification information.
    """

    try:
        parsed_ip = ip_address(ipaddress)

        return {
            "valid": True,
            "ip_address": str(parsed_ip),
            "version": parsed_ip.version,
            "is_private": parsed_ip.is_private,
            "is_global": parsed_ip.is_global
        }

    except ValueError:
        return {
            "valid": False,
            "error": "Invalid IP address"
        }


url = 'https://api.abuseipdb.com/api/v2/check'

headers = {
    "api_key" : api_key,
    "Accept" : "application/JSON"
    }

@mcp.tool()
async def check_ip_reputation(ipaddress:str)->dict:

    """Check the ip reputation and return the json response"""

    params = {
    "ipAddress": ipaddress,
    "maxAgeInDays": 90
}
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                url,
                headers=headers,
                params=params,
                timeout=10.0
            )

            response.raise_for_status()
            return response.json()

    except httpx.TimeoutException:
        return {"error": "API request timed out"}

    except httpx.HTTPStatusError as exc:
        return {
            "error": "API returned an error",
            "status_code": exc.response.status_code
        }

    except httpx.RequestError:
        return {"error": "Network request failed"}

if __name__ =="__main__":
    mcp.run()
