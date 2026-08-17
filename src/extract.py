import requests


class Extract_IBGE:

    def __init__(self):
        pass

    def extract_pnadc(self, variaveis, periodos, sexo="all"):

        url = (
            "https://servicodados.ibge.gov.br/api/v3/agregados/4093/"
            f"periodos/{periodos}/"
            f"variaveis/{variaveis}"
            f"?localidades=N3[26]&classificacao=2[{sexo}]"
        )

        req = requests.get(url)

        print("Status:", req.status_code)
        print("URL:", req.url)

        if req.status_code == 200:
            return req.json()

        print("Erro na requisição:", req.status_code)
        print(req.text[:500])
        return None