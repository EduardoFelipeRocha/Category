# main.py
from category import Category

def print_events(category: Category):
    """Função auxiliar para imprimir os eventos de uma categoria."""
    print(f"\n--- Eventos Registrados para '{category.name}' (ID: {category.id}) ---")
    if not category.events:
        print("Nenhum evento registrado.")
    for event in category.events:
        print(f"-> {event}")
    print("---------------------------------------------------\n")

# --- Teste de Criação e Evento Inicial ---
print("1. Criando uma nova categoria...")
category_original = Category(
    name="Filmes",
    description="Categoria para filmes de todos os gêneros"
)
print("Categoria Original Criada:")
print(category_original)
print_events(category_original)

# --- Parte 1.1: Teste de Serialização ---
print("\n2. Serializando e Reconstruindo a categoria...")
# Serialização
category_dict = category_original.to_dict()
print("\nDicionário (to_dict):")
print(category_dict)

# Reconstrução
category_reconstruida = Category.from_dict(category_dict)
print("\nCategoria Reconstruída (from_dict):")
print(category_reconstruida)

# Verificação de equivalência
# (Os objetos são equivalentes em dados, mas não são a mesma instância em memória)
are_equal = (
    category_original.id == category_reconstruida.id and
    category_original.name == category_reconstruida.name and
    category_original.description == category_reconstruida.description and
    category_original.is_active == category_reconstruida.is_active
)
print(f"\nOs objetos original e reconstruído são equivalentes? {'Sim' if are_equal else 'Não'}")


# --- Parte 1.2: Teste de Eventos de Domínio ---
print("\n3. Executando ciclo de vida e verificando eventos...")
# Atualizando
category_original.update(
    name="Filmes e Séries",
    description="Categoria para filmes e séries de TV"
)
print("\nCategoria atualizada.")

# Desativando
category_original.deactivate()
print("Categoria desativada.")

# Ativando
category_original.activate()
print("Categoria ativada.")

# Exibindo todos os eventos do ciclo de vida
print_events(category_original)