import requests
import urllib3

urllib3.disable_warnings()


def whois_lookup(domain):

    try:

        url = f"https://rdap.org/domain/{domain}"

        response = requests.get(
            url,
            timeout=10,
            verify=False
        )

        data = response.json()

        registrar = "N/A"

        try:
            registrar = (
                data["entities"][0]
                ["vcardArray"][1][1][3]
            )
        except:
            pass

        creation_date = "N/A"
        expiration_date = "N/A"

        events = data.get(
            "events",
            []
        )

        for event in events:

            if event.get(
                "eventAction"
            ) == "registration":

                creation_date = event.get(
                    "eventDate"
                )

            if event.get(
                "eventAction"
            ) == "expiration":

                expiration_date = event.get(
                    "eventDate"
                )

        nameservers = []

        for ns in data.get(
            "nameservers",
            []
        ):

            nameservers.append(
                ns.get(
                    "ldhName",
                    ""
                )
            )

        result = f"""

RDAP
================================

Domaine :
{data.get('ldhName', 'N/A')}

Handle :
{data.get('handle', 'N/A')}

Registrar :
{registrar}

Création :
{creation_date}

Expiration :
{expiration_date}

Serveurs DNS :
{chr(10).join(nameservers)}

Statut :
{", ".join(data.get('status', []))}
"""

        return result

    except Exception as e:

        return (
            f"Erreur RDAP : {e}"
        )