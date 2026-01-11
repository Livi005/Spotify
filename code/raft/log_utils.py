class LogColors:
    # Colores básicos
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Colores personalizados
    LIGHT_BLUE = '\033[94m'  # Mismo que azul normal en terminal
    DARK_BLUE = '\033[34m'   # Azul oscuro
    ORANGE = '\033[38;5;208m'  # Naranja (256 colores)
    PINK = '\033[95m'  # Rosado (mismo que morado)
    LILAC = '\033[38;5;183m'  # Lila

    LIGHT_PURPLE = '\033[38;5;177m'  # Morado claro
    DARK_PURPLE = '\033[38;5;54m'    # Morado oscuro
    PURPLE = '\033[95m'  # Morado normal (ya existente)

    GOLD = '\033[38;5;214m'

    # Nuevos colores verdes
    LIGHT_GREEN = '\033[38;5;120m'  # Verde claro
    DARK_GREEN = '\033[38;5;22m'    # Verde oscuro

    # Nuevos colores grises
    GRAY_DARK = '\033[38;5;235m'  # Gris oscuro
    GRAY = '\033[38;5;244m'       # Gris normal
    GRAY_LIGHT = '\033[38;5;250m'  # Gris claro
    
    # Estilos
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
    # Reset
    RESET = '\033[0m'
    
    # Colores de fondo
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'


def colorize(text, color_code):
    """Envuelve el texto con códigos de color y reset"""
    return f"{color_code}{text}{LogColors.RESET}"


# Funciones de colorización
def blue(text): return colorize(text, LogColors.BLUE)
def red(text): return colorize(text, LogColors.RED)
def green(text): return colorize(text, LogColors.GREEN)
def yellow(text): return colorize(text, LogColors.YELLOW)
def purple(text): return colorize(text, LogColors.PURPLE)
def orange(text): return colorize(text, LogColors.ORANGE)
def pink(text): return colorize(text, LogColors.PINK)
def lilac(text): return colorize(text, LogColors.LILAC)
def light_green(text): return colorize(text, LogColors.LIGHT_GREEN)
def dark_green(text): return colorize(text, LogColors.DARK_GREEN)
def light_purple(text): return colorize(text, LogColors.LIGHT_PURPLE)
def dark_purple(text): return colorize(text, LogColors.DARK_PURPLE)
def gray_dark(text): return colorize(text, LogColors.GRAY_DARK)
def gray(text): return colorize(text, LogColors.GRAY)
def gray_light(text): return colorize(text, LogColors.GRAY_LIGHT)
def gold(text): return colorize(text, LogColors.GOLD)

# Clase para f-strings
class Color:
    """Uso: f"{Color.RED}Error{Color.RESET}" o f"{Color.blue('texto')}" """
    
    # Códigos directamente
    RED = LogColors.RED
    GREEN = LogColors.GREEN
    YELLOW = LogColors.YELLOW
    BLUE = LogColors.BLUE
    PURPLE = LogColors.PURPLE
    ORANGE = LogColors.ORANGE
    PINK = LogColors.PINK
    LILAC = LogColors.LILAC
    LIGHT_GREEN = LogColors.LIGHT_GREEN
    DARK_GREEN = LogColors.DARK_GREEN
    LIGHT_PURPLE = LogColors.LIGHT_PURPLE
    DARK_PURPLE = LogColors.DARK_PURPLE
    GRAY_DARK = LogColors.GRAY_DARK
    GRAY = LogColors.GRAY
    GRAY_LIGHT = LogColors.GRAY_LIGHT
    GOLD = LogColors.GOLD
    RESET = LogColors.RESET
    BOLD = LogColors.BOLD
    UNDERLINE = LogColors.UNDERLINE

    # Métodos estáticos
    @staticmethod
    def blue(text): return blue(text)
    @staticmethod
    def red(text): return red(text)
    @staticmethod
    def green(text): return green(text)
    @staticmethod
    def yellow(text): return yellow(text)
    @staticmethod
    def purple(text): return purple(text)
    @staticmethod
    def orange(text): return orange(text)
    @staticmethod
    def pink(text): return pink(text)
    @staticmethod
    def lilac(text): return lilac(text)
    @staticmethod
    def light_green(text): return light_green(text)
    @staticmethod
    def dark_green(text): return dark_green(text)
    @staticmethod
    def light_purple(text): return light_purple(text)
    @staticmethod
    def dark_purple(text): return dark_purple(text)
    @staticmethod
    def gray_dark(text): return gray_dark(text)
    @staticmethod
    def gray(text): return gray(text)
    @staticmethod
    def gray_light(text): return gray_light(text)
    @staticmethod
    def gold(text):
        return gold(text)


def _get_color_code(color_name):
    """Mapea nombres de color a códigos ANSI, incluyendo nuevos grises"""
    color_map = {
        # Colores básicos
        "red": Color.RED,
        "green": Color.GREEN,
        "yellow": Color.YELLOW,
        "blue": Color.BLUE,
        "purple": Color.PURPLE,
        "cyan": LogColors.CYAN,
        "white": LogColors.WHITE,
        
        # Colores personalizados
        "light_blue": LogColors.LIGHT_BLUE,
        "dark_blue": LogColors.DARK_BLUE,
        "orange": LogColors.ORANGE,
        "pink": LogColors.PINK,
        "lilac": LogColors.LILAC,
        "light_green": LogColors.LIGHT_GREEN,
        "dark_green": LogColors.DARK_GREEN,
        "light_purple": LogColors.LIGHT_PURPLE,
        "dark_purple": LogColors.DARK_PURPLE,
        "gray_dark": LogColors.GRAY_DARK,
        "gray": LogColors.GRAY,
        "gray_light": LogColors.GRAY_LIGHT,
        "gold": Color.GOLD,

        # Estilos
        "bold": LogColors.BOLD,
        "underline": LogColors.UNDERLINE,
    }
    
    # Si ya es un código de color, devolverlo directamente
    if isinstance(color_name, str) and color_name.startswith('\033['):
        return color_name
    
    return color_map.get(color_name.lower(), Color.BLUE)
def log_info(tag: str, message: str, colorize_full: bool = True, logger=None, color: str = "blue"):
    """
    Log de información con color personalizable (azul por defecto).

    Args:
        tag (str): Etiqueta para identificar el contexto del log.
        message (str): Mensaje a registrar.
        colorize_full (bool): Si True, todo el mensaje va en color; si False, solo el tag.
        logger (logging.Logger, optional): Logger específico a usar. Si es None, usa logging por defecto.
        color (str): Nombre del color o estilo a usar. Colores y estilos disponibles:
            - Básicos: red, green, yellow, blue, purple, cyan, white
            - Personalizados: light_blue, dark_blue, orange, pink, lilac
            - Verdes: light_green, dark_green
            - Morados: light_purple, dark_purple
            - Grises: gray_dark, gray, gray_light
            - Estilos: bold, underline
    """
    import logging
    color_code = _get_color_code(color)
    log_func = logger.info if logger else logging.info
    if colorize_full:
        log_func(f"{color_code}[{tag}]{Color.RESET} {color_code}{message}{Color.RESET}")
    else:
        log_func(f"{color_code}[{tag}]{Color.RESET} {message}")


def log_error(tag: str, message: str, colorize_full: bool = True, logger=None, color: str = "red"):
    """
    Log de error con color personalizable (rojo por defecto).

    Args:
        tag (str): Etiqueta para identificar el contexto del log.
        message (str): Mensaje a registrar.
        colorize_full (bool): Si True, todo el mensaje va en color; si False, solo el tag.
        logger (logging.Logger, optional): Logger específico a usar. Si es None, usa logging por defecto.
        color (str): Nombre del color o estilo a usar. Colores y estilos disponibles:
            - Básicos: red, green, yellow, blue, purple, cyan, white
            - Personalizados: light_blue, dark_blue, orange, pink, lilac
            - Verdes: light_green, dark_green
            - Morados: light_purple, dark_purple
            - Grises: gray_dark, gray, gray_light
            - Estilos: bold, underline
    """
    import logging
    color_code = _get_color_code(color)
    log_func = logger.error if logger else logging.error
    if colorize_full:
        log_func(f"{color_code}[{tag}]{Color.RESET} {color_code}{message}{Color.RESET}")
    else:
        log_func(f"{color_code}[{tag}]{Color.RESET} {message}")


def log_warning(tag: str, message: str, colorize_full: bool = True, logger=None, color: str = "yellow"):
    """
    Log de advertencia con color personalizable (amarillo por defecto).

    Args:
        tag (str): Etiqueta para identificar el contexto del log.
        message (str): Mensaje a registrar.
        colorize_full (bool): Si True, todo el mensaje va en color; si False, solo el tag.
        logger (logging.Logger, optional): Logger específico a usar. Si es None, usa logging por defecto.
        color (str): Nombre del color o estilo a usar. Colores y estilos disponibles:
            - Básicos: red, green, yellow, blue, purple, cyan, white
            - Personalizados: light_blue, dark_blue, orange, pink, lilac
            - Verdes: light_green, dark_green
            - Morados: light_purple, dark_purple
            - Grises: gray_dark, gray, gray_light
            - Estilos: bold, underline
    """
    import logging
    color_code = _get_color_code(color)
    log_func = logger.warning if logger else logging.warning
    if colorize_full:
        log_func(f"{color_code}[{tag}]{Color.RESET} {color_code}{message}{Color.RESET}")
    else:
        log_func(f"{color_code}[{tag}]{Color.RESET} {message}")


def log_success(tag: str, message: str, colorize_full: bool = True, logger=None, color: str = "green"):
    """
    Log de éxito con color personalizable (verde por defecto).

    Args:
        tag (str): Etiqueta para identificar el contexto del log.
        message (str): Mensaje a registrar.
        colorize_full (bool): Si True, todo el mensaje va en color; si False, solo el tag.
        logger (logging.Logger, optional): Logger específico a usar. Si es None, usa logging por defecto.
        color (str): Nombre del color o estilo a usar. Colores y estilos disponibles:
            - Básicos: red, green, yellow, blue, purple, cyan, white
            - Personalizados: light_blue, dark_blue, orange, pink, lilac
            - Verdes: light_green, dark_green
            - Morados: light_purple, dark_purple
            - Grises: gray_dark, gray, gray_light
            - Estilos: bold, underline
    """
    import logging
    color_code = _get_color_code(color)
    log_func = logger.info if logger else logging.info
    if colorize_full:
        log_func(f"{color_code}[{tag}]{Color.RESET} {color_code}{message}{Color.RESET}")
    else:
        log_func(f"{color_code}[{tag}]{Color.RESET} {message}")
