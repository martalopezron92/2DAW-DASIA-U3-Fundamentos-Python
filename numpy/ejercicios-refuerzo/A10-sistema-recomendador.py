import numpy as np

valoraciones = np.array([
    [5, 3, 0, 1, 4, 2],
    [4, 0, 0, 1, 3, 5],
    [1, 1, 0, 5, 0, 3],
    [0, 0, 5, 4, 0, 0],
    [5, 4, 4, 0, 3, 0]
])
peliculas = ["Matrix", "Titanic", "Avatar", "Inception", "Interstellar", "Star Wars"]


def similitud_coseno(user1, user2):

    mask = (user1 > 0) & (user2 > 0)
    return np.dot(user1[mask],user2[mask])/(np.linalg.norm(user1[mask]) * np.linalg.norm(user2[mask]))


def recomendador(usr, valoraciones, peliculas, x_sim):

    # Matriz de similitud entre usuarios
    matrix_sim = [similitud_coseno(valoraciones[i], valoraciones[j]) for i in range(valoraciones.shape[0]) for j in range(valoraciones.shape[0])]
    matrix_sim = np.array(matrix_sim).reshape(valoraciones.shape[0], valoraciones.shape[0])
        

    # Seleccionamos usuarios similares
    indices = np.arange(matrix_sim.shape[0])
    mask = (matrix_sim[usr] > x_sim) & (matrix_sim[usr] < 1)
    usr_sim = indices[mask]

    # Calculamos la puntuación ponderada para cada película
    score = np.zeros(valoraciones.shape[1])
    for id_film in range(valoraciones.shape[1]):    
        numerador = np.sum(matrix_sim[usr, usr_sim] * valoraciones[usr_sim, id_film])
        denominador = np.sum(matrix_sim[usr, usr_sim])
        score[id_film] = numerador / denominador if denominador != 0 else 0
    
    # Ordenamos las películas por puntuación
    ind_film_recom = np.argsort(score)[::-1]
    print(f"Recomendaciones para el usuario {usr}:")
    for id_film in ind_film_recom:
        if valoraciones[usr, id_film] == 0:
            print(f"{peliculas[id_film]}: puntuación estimada {score[id_film]:.2f}")    

        
recomendador(0, valoraciones, peliculas, 0.8)
recomendador(2, valoraciones, peliculas, 0.8)



   
   

