def calcular_promedio(num1,num2):
    return (num1/num2)

def convertir_segundos(duracion):
    minutos,segundos = duracion.split(":")
    return int(minutos)*60 + int(segundos)

def duracion_total(playlist):
    total=0
    for c in playlist:
        total += convertir_segundos(c["duration"])
    return total        

def extremos(playlist):
    mas_larga = ""
    mas_corta = ""

    for cancion in playlist:
        seg = convertir_segundos(cancion["duration"])
        if mas_larga is "" or seg > mas_larga[1]:
            mas_larga = (cancion["title"], seg, cancion["duration"])
        if mas_corta is "" or seg < mas_corta[1]:
            mas_corta = (cancion["title"], seg, cancion["duration"])
    return mas_larga, mas_corta

def calcular_puntaje_ronda(puntaje_jueces):
    return sum(puntaje_jueces.values())


def procesar_ronda(ronda, stats):
    resultados = {}

    for nombre, jueces in ronda['scores'].items():
        puntaje = calcular_puntaje_ronda(jueces)
        resultados[nombre] = puntaje
        if nombre not in stats:
            stats[nombre] = {
                "total": 0,
                "ganadas": 0,
                "mejor": 0,
                "rondas": 0
            }
        stats[nombre]["total"] += puntaje
        stats[nombre]["rondas"] += 1
        stats[nombre]["mejor"] = max(stats[nombre]["mejor"], puntaje)
    ganador = max(resultados, key=resultados.get)
    stats[ganador]["ganadas"] += 1
    return resultados, ganador

def imprimir_tabla(stats):
    nombres = list(stats.keys())
    for i in range(len(nombres)):
        for j in range(i + 1, len(nombres)):
            if stats[nombres[j]]["total"] > stats[nombres[i]]["total"]:
                nombres[i], nombres[j] = nombres[j], nombres[i]

    print("Tabla de posiciones:")
    for nombre in nombres:
        print(f"  {nombre}: {stats[nombre]['total']} pts")  