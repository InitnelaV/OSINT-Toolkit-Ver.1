import whois


def whois_lookup(domain):

    try:

        w = whois.whois(domain)

        creation_date = w.creation_date
        expiration_date = w.expiration_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        if isinstance(expiration_date, list):
            expiration_date = expiration_date[0]

        result = f"""
WHOIS

Domaine :
{domain}

Registrar :
{w.registrar}

Création :
{creation_date}

Expiration :
{expiration_date}
"""

        return result

    except Exception as e:

        return f"""
WHOIS

Impossible de récupérer les informations.

Erreur :
{e}
"""