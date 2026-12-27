import dns.resolver


def dns_lookup(domain):

    domain = domain.replace(
        "https://",
        ""
    )

    domain = domain.replace(
        "http://",
        ""
    )

    domain = domain.replace(
        "www.",
        ""
    )

    domain = domain.strip("/")

    output = []

    records = [
        "A",
        "AAAA",
        "MX",
        "NS",
        "TXT"
    ]

    for record_type in records:

        output.append(
            f"\n[{record_type}]"
        )

        try:

            answers = dns.resolver.resolve(
                domain,
                record_type
            )

            for answer in answers:

                if record_type == "MX":

                    output.append(
                        f"Priorité {answer.preference} -> {answer.exchange}"
                    )

                else:

                    output.append(
                        str(answer)
                    )

        except Exception:

            output.append(
                "Aucun enregistrement trouvé"
            )

    return "\n".join(output)