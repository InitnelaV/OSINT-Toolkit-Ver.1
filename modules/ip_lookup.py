import requests


def ip_lookup(ip):

    try:

        url = f"http://ip-api.com/json/{ip}"

        response = requests.get(
            url,
            timeout=10
        )

        data = response.json()

        result = f"""
IP : {ip}

Pays : {data.get('country', 'N/A')}
Région : {data.get('regionName', 'N/A')}
Ville : {data.get('city', 'N/A')}
FAI : {data.get('isp', 'N/A')}
Organisation : {data.get('org', 'N/A')}
"""

        return result

    except Exception as e:

        return f"Erreur : {e}"
