import json
import pathlib
import subprocess
import sys
import tempfile


def username_lookup(username):
    """
    Recherche un pseudonyme à l'aide de Maigret
    et retourne les profils trouvés.
    """

    try:

        temp_dir = tempfile.mkdtemp()

        result = subprocess.run(
            [
                "C:\\Python3.11.5\\python.exe",
                "-m",
                "maigret",
                username,
                "-J",
                "simple",
                "--folderoutput",
                temp_dir,
                "--top-sites",
                "20"
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        json_files = list(
            pathlib.Path(temp_dir).glob("*.json")
        )

        if not json_files:

            return (
                "Aucun rapport JSON trouvé.\n\n"
                f"Erreur :\n{result.stderr}"
            )

        json_file = json_files[0]

        with open(
            json_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        output = []

        for site_name, site_data in data.items():

            status_info = site_data.get(
                "status",
                {}
            )

            if status_info.get("status") != "Claimed":
                continue

            ids = status_info.get(
                "ids",
                {}
            )

            bloc = [
                f"✅ {site_name}",
                f"URL : {status_info.get('url', '')}"
            ]

            fullname = ids.get("fullname")
            if fullname:
                bloc.append(f"Nom : {fullname}")

            followers = ids.get("follower_count")
            if followers:
                bloc.append(f"Followers : {followers}")

            repos = ids.get("public_repos_count")
            if repos:
                bloc.append(f"Repos : {repos}")

            bio = ids.get("bio")
            if bio:
                bloc.append(f"Bio : {bio}")

            output.append(
                "\n".join(bloc)
            )

        if not output:
            return "Aucun profil trouvé."

        separator = "\n\n" + ("-" * 50) + "\n\n"

        return separator.join(output)

    except Exception as e:

        return (
            f"Erreur lors de la recherche "
            f"du pseudonyme : {e}"
        )