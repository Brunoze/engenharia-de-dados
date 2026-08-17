import json
import os


class load:

    def load_json(self, nome_arquivo, data):
        os.makedirs("dados", exist_ok=True)

        caminho = f"dados/{nome_arquivo}.json"

        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(data, arquivo, ensure_ascii=False, indent=4)

        print(f"Dados salvos em: {caminho}")