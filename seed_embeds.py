# seed_embeds.py

import random
from typing import TypedDict

import ollama
from sqlalchemy import text
from sqlalchemy.orm import Session

from db.db import SessionLocal, init_db
from db.models import Product


EMBEDDING_MODEL = "nomic-embed-text"
TOTAL_PRODUCTS = 1000
BATCH_SIZE = 32
SEED = 20260507
EMBEDDING_DIMENSIONS = 768


class ProductTemplate(TypedDict):
    name: str
    kind: str
    attributes: list[str]
    use_cases: list[str]
    search_terms: list[str]
    min_price: int
    max_price: int


class ProductSeed(TypedDict):
    name: str
    category: str
    description: str
    stock: int
    price: int
    kind: str
    attributes: list[str]
    use_cases: list[str]
    search_terms: list[str]


PRODUCT_CATALOG: dict[str, list[ProductTemplate]] = {
    "Electronica": [
        {
            "name": "Auriculares bluetooth",
            "kind": "audio personal inalambrico",
            "attributes": ["cancelacion de ruido", "microfono integrado", "estuche de carga"],
            "use_cases": ["musica", "llamadas", "trabajo remoto", "viajes"],
            "search_terms": ["auriculares para llamadas", "audio sin cables", "manos libres"],
            "min_price": 18000,
            "max_price": 180000,
        },
        {
            "name": "Monitor LED",
            "kind": "pantalla para computadora",
            "attributes": ["alta resolucion", "bajo consumo", "base regulable"],
            "use_cases": ["oficina", "estudio", "programacion", "gaming casual"],
            "search_terms": ["monitor para trabajar", "pantalla externa", "display para notebook"],
            "min_price": 120000,
            "max_price": 650000,
        },
        {
            "name": "Power bank",
            "kind": "bateria externa portatil",
            "attributes": ["carga rapida", "USB-C", "indicador de bateria"],
            "use_cases": ["viajes", "emergencias", "uso diario", "camping"],
            "search_terms": ["cargador portatil", "bateria para celular", "energia movil"],
            "min_price": 22000,
            "max_price": 140000,
        },
    ],
    "Hogar": [
        {
            "name": "Lampara de escritorio",
            "kind": "iluminacion para mesa de trabajo",
            "attributes": ["luz LED", "brazo ajustable", "tono regulable"],
            "use_cases": ["lectura", "home office", "estudio", "mesa de luz"],
            "search_terms": ["luz para estudiar", "lampara para trabajar", "iluminacion focal"],
            "min_price": 16000,
            "max_price": 95000,
        },
        {
            "name": "Silla ergonomica",
            "kind": "mueble de oficina",
            "attributes": ["soporte lumbar", "altura regulable", "respaldo respirable"],
            "use_cases": ["trabajo remoto", "oficina", "estudio prolongado"],
            "search_terms": ["silla comoda", "silla para escritorio", "silla postural"],
            "min_price": 95000,
            "max_price": 480000,
        },
        {
            "name": "Organizador de cocina",
            "kind": "almacenamiento domestico",
            "attributes": ["modular", "apilable", "facil limpieza"],
            "use_cases": ["ordenar alacena", "optimizar espacios", "guardar utensilios"],
            "search_terms": ["orden para cocina", "contenedor organizador", "ahorro de espacio"],
            "min_price": 8000,
            "max_price": 70000,
        },
    ],
    "Ropa": [
        {
            "name": "Campera urbana",
            "kind": "abrigo casual",
            "attributes": ["impermeable", "bolsillos internos", "corte moderno"],
            "use_cases": ["invierno", "uso diario", "salidas informales"],
            "search_terms": ["abrigo liviano", "campera para lluvia", "ropa urbana"],
            "min_price": 55000,
            "max_price": 260000,
        },
        {
            "name": "Zapatillas deportivas",
            "kind": "calzado deportivo",
            "attributes": ["suela antideslizante", "amortiguacion", "tela respirable"],
            "use_cases": ["correr", "gimnasio", "caminar", "uso diario"],
            "search_terms": ["calzado comodo", "zapatillas para correr", "zapatillas fitness"],
            "min_price": 45000,
            "max_price": 300000,
        },
        {
            "name": "Remera basica",
            "kind": "prenda casual",
            "attributes": ["algodon", "calce regular", "facil lavado"],
            "use_cases": ["uso diario", "capas de ropa", "verano"],
            "search_terms": ["remera lisa", "camiseta comoda", "ropa basica"],
            "min_price": 9000,
            "max_price": 55000,
        },
    ],
    "Deportes": [
        {
            "name": "Mancuernas ajustables",
            "kind": "equipo de fuerza",
            "attributes": ["peso regulable", "agarre antideslizante", "compactas"],
            "use_cases": ["entrenar en casa", "fuerza", "rehabilitacion", "musculacion"],
            "search_terms": ["pesas para casa", "equipo de gimnasio", "entrenamiento muscular"],
            "min_price": 35000,
            "max_price": 240000,
        },
        {
            "name": "Colchoneta yoga",
            "kind": "accesorio de entrenamiento",
            "attributes": ["antideslizante", "acolchada", "facil de transportar"],
            "use_cases": ["yoga", "pilates", "elongacion", "ejercicio en piso"],
            "search_terms": ["mat para yoga", "colchoneta para ejercicios", "base antideslizante"],
            "min_price": 14000,
            "max_price": 90000,
        },
        {
            "name": "Botella deportiva",
            "kind": "hidratacion portatil",
            "attributes": ["libre de BPA", "tapa hermetica", "agarre comodo"],
            "use_cases": ["gimnasio", "ciclismo", "running", "oficina"],
            "search_terms": ["botella para entrenar", "hidratacion", "cantimplora deportiva"],
            "min_price": 7000,
            "max_price": 50000,
        },
    ],
    "Libreria": [
        {
            "name": "Cuaderno universitario",
            "kind": "articulo escolar",
            "attributes": ["hojas rayadas", "tapa dura", "anillado resistente"],
            "use_cases": ["tomar apuntes", "facultad", "clases", "organizacion"],
            "search_terms": ["cuaderno para estudiar", "apuntes universitarios", "material escolar"],
            "min_price": 4000,
            "max_price": 35000,
        },
        {
            "name": "Agenda semanal",
            "kind": "planificador personal",
            "attributes": ["vista semanal", "separadores", "espacio para notas"],
            "use_cases": ["organizar tareas", "planificar trabajo", "seguimiento de habitos"],
            "search_terms": ["planner", "organizador semanal", "agenda de trabajo"],
            "min_price": 6000,
            "max_price": 45000,
        },
        {
            "name": "Marcadores de colores",
            "kind": "util escolar y creativo",
            "attributes": ["punta fina", "tinta lavable", "colores surtidos"],
            "use_cases": ["dibujar", "resaltar", "manualidades", "estudiar"],
            "search_terms": ["fibrones", "marcadores para estudiar", "colores para arte"],
            "min_price": 5000,
            "max_price": 40000,
        },
    ],
    "Belleza": [
        {
            "name": "Crema hidratante",
            "kind": "cuidado facial",
            "attributes": ["textura liviana", "uso diario", "piel sensible"],
            "use_cases": ["hidratar rostro", "rutina facial", "cuidado de piel seca"],
            "search_terms": ["crema para la cara", "hidratacion facial", "skincare"],
            "min_price": 9000,
            "max_price": 85000,
        },
        {
            "name": "Protector solar",
            "kind": "proteccion de piel",
            "attributes": ["FPS alto", "resistente al agua", "absorcion rapida"],
            "use_cases": ["playa", "uso diario", "deporte al aire libre", "verano"],
            "search_terms": ["bloqueador solar", "cuidado contra el sol", "proteccion UV"],
            "min_price": 12000,
            "max_price": 90000,
        },
        {
            "name": "Shampoo nutritivo",
            "kind": "cuidado capilar",
            "attributes": ["reparador", "brillo", "uso frecuente"],
            "use_cases": ["cabello seco", "rutina de ducha", "cuidado diario"],
            "search_terms": ["lavado de pelo", "shampoo reparador", "cabello saludable"],
            "min_price": 7000,
            "max_price": 55000,
        },
    ],
    "Jugueteria": [
        {
            "name": "Bloques de construccion",
            "kind": "juguete didactico",
            "attributes": ["piezas encastrables", "colores surtidos", "estimula creatividad"],
            "use_cases": ["juego infantil", "aprendizaje", "motricidad fina"],
            "search_terms": ["bloques para chicos", "juguete creativo", "construccion infantil"],
            "min_price": 13000,
            "max_price": 110000,
        },
        {
            "name": "Juego de mesa",
            "kind": "entretenimiento grupal",
            "attributes": ["reglas simples", "partidas cortas", "para familia"],
            "use_cases": ["reuniones", "noche familiar", "jugar con amigos"],
            "search_terms": ["juego familiar", "entretenimiento de mesa", "regalo para chicos"],
            "min_price": 10000,
            "max_price": 95000,
        },
        {
            "name": "Kit cientifico",
            "kind": "juguete educativo",
            "attributes": ["experimentos guiados", "material didactico", "seguro para chicos"],
            "use_cases": ["aprender ciencia", "regalo educativo", "actividades escolares"],
            "search_terms": ["experimentos para ninos", "juguete STEM", "aprendizaje cientifico"],
            "min_price": 18000,
            "max_price": 130000,
        },
    ],
    "Herramientas": [
        {
            "name": "Taladro electrico",
            "kind": "herramienta electrica",
            "attributes": ["velocidad variable", "mandril reforzado", "modo percutor"],
            "use_cases": ["perforar pared", "instalaciones", "bricolaje", "obra liviana"],
            "search_terms": ["taladro para casa", "herramienta para pared", "perforadora"],
            "min_price": 45000,
            "max_price": 280000,
        },
        {
            "name": "Caja de herramientas",
            "kind": "organizador de herramientas",
            "attributes": ["compartimentos", "traba segura", "manija resistente"],
            "use_cases": ["guardar herramientas", "taller", "reparaciones domesticas"],
            "search_terms": ["maletin de herramientas", "organizador de taller", "caja plastica"],
            "min_price": 18000,
            "max_price": 120000,
        },
        {
            "name": "Set de llaves",
            "kind": "herramientas manuales",
            "attributes": ["medidas surtidas", "acero resistente", "estuche incluido"],
            "use_cases": ["mecanica", "reparaciones", "mantenimiento", "armado de muebles"],
            "search_terms": ["llaves combinadas", "kit de llaves", "herramientas para reparar"],
            "min_price": 20000,
            "max_price": 160000,
        },
    ],
}

QUALITIES = [
    "compacta",
    "premium",
    "economica",
    "resistente",
    "liviana",
    "moderna",
    "profesional",
    "minimalista",
    "reforzada",
    "versatil",
]


def pick_many(rng: random.Random, values: list[str], min_items: int, max_items: int) -> list[str]:
    amount = rng.randint(min_items, min(max_items, len(values)))
    return rng.sample(values, amount)


def build_embedding_text(product: ProductSeed) -> str:
    """Texto rico y estable para mejorar similitud semantica."""
    return " ".join(
        [
            f"Producto: {product['name']}.",
            f"Categoria: {product['category']}.",
            f"Tipo: {product['kind']}.",
            f"Descripcion: {product['description']}",
            f"Atributos: {', '.join(product['attributes'])}.",
            f"Usos: {', '.join(product['use_cases'])}.",
            f"Consultas relacionadas: {', '.join(product['search_terms'])}.",
        ]
    )


def generate_products(total: int = TOTAL_PRODUCTS, seed: int = SEED) -> list[ProductSeed]:
    rng = random.Random(seed)
    products: list[ProductSeed] = []
    categories = sorted(PRODUCT_CATALOG.keys())

    for i in range(1, total + 1):
        category = categories[(i - 1) % len(categories)]
        template = rng.choice(PRODUCT_CATALOG[category])
        quality = rng.choice(QUALITIES)
        attributes = pick_many(rng, template["attributes"], 2, 3)
        use_cases = pick_many(rng, template["use_cases"], 2, 4)
        search_terms = pick_many(rng, template["search_terms"], 2, 3)

        name = f"{template['name']} version {quality} #{i:04d}"
        description = (
            f"{template['name']} en version {quality} para {', '.join(use_cases)}. "
            f"Tipo: {template['kind']}. "
            f"Caracteristicas principales: {', '.join(attributes)}."
        )

        products.append(
            {
                "name": name,
                "category": category,
                "description": description,
                "stock": rng.randint(0, 250),
                "price": rng.randint(template["min_price"], template["max_price"]),
                "kind": template["kind"],
                "attributes": attributes,
                "use_cases": use_cases,
                "search_terms": search_terms,
            }
        )

    return products


def embed_texts(texts: list[str]) -> list[list[float]]:
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=texts,
    )

    embeddings = response["embeddings"]

    if not embeddings:
        raise RuntimeError("Ollama no devolvio embeddings.")

    return embeddings


def reset_products_table(db: Session) -> None:
    """Vacia products y reinicia su autoincremento para seeds replicables."""
    db.execute(text("TRUNCATE TABLE products RESTART IDENTITY CASCADE"))
    db.commit()


def seed_products(db: Session) -> None:
    products = generate_products()
    inserted = 0

    for start in range(0, len(products), BATCH_SIZE):
        batch = products[start : start + BATCH_SIZE]
        texts = [build_embedding_text(product) for product in batch]
        embeddings = embed_texts(texts)

        for product_data, embedding in zip(batch, embeddings):
            if len(embedding) != EMBEDDING_DIMENSIONS:
                raise ValueError(
                    f"Dimension inesperada: {len(embedding)}. "
                    "Ajusta VECTOR(...) en tu modelo Product."
                )

            product = Product(
                name=product_data["name"],
                category=product_data["category"],
                description=product_data["description"],
                stock=product_data["stock"],
                price=product_data["price"],
                embedding=embedding,
            )

            db.add(product)

        db.commit()
        inserted += len(batch)
        print(f"Insertados {inserted}/{TOTAL_PRODUCTS} productos")


def main() -> None:
    init_db()

    db = SessionLocal()

    try:
        reset_products_table(db)
        seed_products(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
