from src.extract import Extract_IBGE
from src.load import load


ext = Extract_IBGE()

periodos = (
    "201201|201202|201203|201204|"
    "201301|201302|201303|201304|"
    "201401|201402|201403|201404"
)

variaveis = "4096|4099|12466"

data = ext.extract_pnadc(
    variaveis=variaveis,
    periodos=periodos,
    sexo="all"
)

if data:
    ld = load()
    ld.load_json("pernambuco", data)