from modules.dns_lookup import dns_lookup


def email_lookup(email):
    """
    Analyse une adresse email et récupère
    les informations DNS du domaine.
    """

    try:

        if "@" not in email:
            return "Adresse email invalide."

        domain = email.split("@")[1]

        result = []

        result.append(
            f"Email : {email}"
        )

        result.append(
            f"Domaine : {domain}"
        )

        result.append("")

        result.append(
            dns_lookup(domain)
        )

        return "\n".join(result)

    except Exception as e:

        return (
            f"Erreur lors de l'analyse "
            f"de l'email : {e}"
        )