from datetime import date, timedelta

# Parámetros globales de configuración de la app

# Benchmark por defecto para CAPM
DEFAULT_BENCHMARK = "^GSPC"

# Tasa libre de riesgo anual (por ejemplo, 3% = 0.03)
RISK_FREE_RATE = 0.03

# Número de días de trading en un año (aprox.)
TRADING_DAYS_PER_YEAR = 252

# Rangos de años disponibles para selección rápida
AVAILABLE_YEARS = {
    "1 año": 1,
    "3 años": 3,
    "5 años": 5,
}

def get_default_date_range(years: int = 3):
    """
    Devuelve una tupla (start_date, end_date) basada en el número de años hacia atrás.
    """
    end = date.today()
    start = end - timedelta(days=365 * years)
    return start, end
