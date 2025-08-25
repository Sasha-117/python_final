# analysis.py
import networkx as nx
import matplotlib.pyplot as plt

def show_clients_graph(df_orders, df_clients, df_products):
    """
    Строим граф связей клиентов по общим товарам.
    
    Parameters
    ----------
    df_orders : pd.DataFrame
        DataFrame с заказами.
    df_clients : pd.DataFrame
        DataFrame с клиентами.
    df_products : pd.DataFrame
        DataFrame с товарами.
    """
    # Создаем граф
    G = nx.Graph()

    # Получаем уникальные клиенты
    clients_list = df_clients["Имя"].values.tolist()

    # Построение связей: клиенты связанные по общим товарам
    for product in df_products["Название"]:
        # Получаем клиентов, заказы которых на этот товар
        clients_for_product = df_orders[df_orders["Товар"] == product]["Клиент"].values.tolist()
        # Связь между каждым парой клиентов, кто заказывал один товар
        for i in range(len(clients_for_product)):
            for j in range(i+1, len(clients_for_product)):
                c1, c2 = clients_for_product[i], clients_for_product[j]
                if G.has_edge(c1, c2):
                    G[c1][c2]['weight'] += 1
                else:
                    G.add_edge(c1, c2, weight=1)

    
    plt.figure(figsize=(10,8))
    pos = nx.spring_layout(G, seed=42)
    edges = G.edges()
    weights = [G[u][v]['weight'] for u, v in edges]

    nx.draw(G, pos, with_labels=True, node_size=500, node_color='lightblue', width=weights)
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): G[u][v]['weight'] for u, v in edges})

    plt.title("Граф связей клиентов по общим товарам")
    plt.show()