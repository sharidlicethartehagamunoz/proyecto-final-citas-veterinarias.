# PROYECTO FINAL 3 - CITAS VETERINARIAS
# Estudiante: Sharid Liceth Artehaga

nombres = ["moro", "lulu", "kiki","lio", "canservero", "ikaro", "luz", "Canela", "mononoke", "Toby", "Pelusa"]
especies = ["perro", "vaca", "cuy" , "gato", "tortuga", "conejo", "loro", "raton", "gallo", "pez", "hámster"]
responsables = ["Ana Gómez", "Carlos Ruiz", "Laura Pérez", "Pedro López", "Sofía Torres",
                "Andrés Mejía", "Valentina Rojas", "camila muñoz" ,"sebastian Castaño", "Camila Díaz", "Daniela Ríos"]


servicios = ["Consulta", "Vacunación", "Baño"]
precios = [45000, 60000, 35000]

horarios = ["8:00", "9:00", "10:00", "11:00"]
cita_mascota = ["", "", "", ""]
cita_servicio = [-1, -1, -1, -1]
cita_adicional = [0.0, 0.0, 0.0, 0.0]


def formato_pesos(valor):

    if valor % 1 == 0:
        texto = f"{valor:,.0f}"
        texto = texto.replace(",", ".")
    else:
        texto = f"{valor:,.2f}"
        texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return "$" + texto


def pausa():

    input("\nPresione Enter para volver al menú principal...")


def pedir_texto(mensaje):
    texto = input(mensaje).strip()
    while texto == "":
        print("Aviso: no puede estar vacío.")
        texto = input(mensaje).strip()
    return texto


def pedir_entero(mensaje, minimo, maximo):

    while True:
        texto = input(mensaje).strip()
        if texto.isdecimal():
            numero = int(texto)
            if minimo <= numero <= maximo:
                return numero
        print("Aviso: ingrese un número entre", minimo, "y", maximo)


def pedir_costo_adicional(mensaje):

    while True:
        texto = input(mensaje).strip()
        if texto.replace(".", "").replace(",", "").isdecimal():
            if "," in texto:

                texto = texto.replace(".", "").replace(",", ".")
            else:
                partes = texto.split(".")

                if len(partes) > 1 and partes[0] != "0" and all(len(p) == 3 for p in partes[1:]):
                    texto = texto.replace(".", "")
            try:
                numero = float(texto)
                if numero <= 1000000000:
                    return numero
                print("Aviso: el costo es demasiado grande.")
                continue
            except ValueError:
                pass
        print("Aviso: ingrese un número válido, sin signo negativo (ejemplos: 0, 5500, 5500.50, 5.500).")


def buscar_mascota(nombre):

    for i in range(len(nombres)):
        if nombres[i].lower() == nombre.lower():
            return i
    return -1


def buscar_cita_de_mascota(nombre):

    for i in range(len(horarios)):
        if cita_mascota[i] != "" and cita_mascota[i].lower() == nombre.lower():
            return i
    return -1


def costo_total(h):

    return precios[cita_servicio[h]] + cita_adicional[h]


def mostrar_lista_corta():
    for i in range(len(nombres)):
        h = buscar_cita_de_mascota(nombres[i])
        if h == -1:
            estado = "sin cita activa"
        else:
            estado = "cita activa a las " + horarios[h]
        print("   -", nombres[i], "(" + especies[i] + ") -", estado)


def mostrar_datos_cita(h, estado):
    pos = buscar_mascota(cita_mascota[h])
    print("   Horario:", horarios[h])
    print("   Mascota:", nombres[pos])
    print("   Especie:", especies[pos])
    print("   Responsable:", responsables[pos])
    print("   Servicio:", servicios[cita_servicio[h]])
    print("   Precio del servicio:", formato_pesos(precios[cita_servicio[h]]))
    print("   Costo adicional:", formato_pesos(cita_adicional[h]))
    print("   Costo total:", formato_pesos(costo_total(h)))
    print("   Estado:", estado)


def mostrar_estado_horarios():
    for h in range(len(horarios)):
        if cita_mascota[h] == "":
            print("   ", horarios[h], "-> LIBRE")
        else:
            print("   ", horarios[h], "-> OCUPADO por", cita_mascota[h], "(", servicios[cita_servicio[h]], ")")


def registrar_mascota():
    print("\n--- REGISTRAR MASCOTA ---")
    nombre = pedir_texto("Nombre de la mascota: ")
    if buscar_mascota(nombre) != -1:
        print("Aviso: ya existe una mascota registrada con el nombre", nombre)
        return
    especie = pedir_texto("Especie (perro, gato, etc.): ")
    responsable = pedir_texto("Nombre del responsable: ")

    nombres.append(nombre)
    especies.append(especie)
    responsables.append(responsable)

    print("\nRegistro realizado correctamente:")
    print("   Mascota:", nombre)
    print("   Especie:", especie)
    print("   Responsable:", responsable)
    print("Total de mascotas registradas:", len(nombres))
    print("Para registrar otra mascota, elija de nuevo la opción 1 del menú.")


def ver_todas_las_mascotas():
    print("\n==============================")
    print("      TODAS LAS MASCOTAS")
    print("==============================")
    if len(nombres) == 0:
        print("Todavía no hay mascotas registradas.")
    else:
        for i in range(len(nombres)):
            print(i + 1, ")", "Nombre:", nombres[i], "| Especie:", especies[i], "| Responsable:", responsables[i])
        print("Total de mascotas:", len(nombres))
    print("==============================")


def buscar_mascota_por_nombre():
    print("\n--- BUSCAR MASCOTA POR NOMBRE ---")
    if len(nombres) == 0:
        print("Todavía no hay mascotas registradas.")
        return
    print("Mascotas registradas:")
    mostrar_lista_corta()
    nombre = pedir_texto("\nEscriba el nombre de la mascota que busca: ")

    print("\n==============================")
    print("    RESULTADO DE LA BÚSQUEDA")
    print("==============================")
    pos = buscar_mascota(nombre)
    if pos != -1:
        print("Resultado: SÍ aparece en el registro.")
        print("   Nombre:", nombres[pos])
        print("   Especie:", especies[pos])
        print("   Responsable:", responsables[pos])
        h = buscar_cita_de_mascota(nombres[pos])
        if h == -1:
            print("   Cita activa: ninguna")
        else:
            print("   Cita activa:", horarios[h], "-", servicios[cita_servicio[h]])
    else:
        print("Resultado: NO aparece en el registro ninguna mascota llamada", nombre)

        encontradas = 0
        for i in range(len(nombres)):
            if nombre.lower() in nombres[i].lower():
                if encontradas == 0:
                    print("Nombres parecidos que sí están registrados:")
                print("   -", nombres[i], "| Especie:", especies[i], "| Responsable:", responsables[i])
                encontradas += 1
    print("==============================")


def consultar_mascotas():
    opcion_consulta = 0
    while opcion_consulta != 3:
        print("\n--- CONSULTAR MASCOTAS ---")
        print("1. Ver todas las mascotas")
        print("2. Buscar mascota por nombre")
        print("3. Volver al menú principal")
        opcion_consulta = pedir_entero("Elija una opción del submenú (1-3): ", 1, 3)
        if opcion_consulta == 1:
            ver_todas_las_mascotas()
            input("\nPresione Enter para volver al submenú de consulta...")
        elif opcion_consulta == 2:
            buscar_mascota_por_nombre()
            input("\nPresione Enter para volver al submenú de consulta...")


def agendar_cita():
    print("\n--- AGENDAR CITA ---")
    if len(nombres) == 0:
        print("Aviso: todavía no hay mascotas registradas. Primero use la opción 1.")
        return

    print("Mascotas registradas:")
    mostrar_lista_corta()
    nombre = pedir_texto("\nNombre de la mascota: ")
    pos = buscar_mascota(nombre)
    if pos == -1:
        print("Aviso: la mascota", nombre, "no está en la lista de registradas.")
        print("No se puede agendar una mascota no registrada. Regístrela primero con la opción 1.")
        return
    if buscar_cita_de_mascota(nombres[pos]) != -1:
        print("Aviso:", nombres[pos], "ya tiene una cita activa. Solo se permite una.")
        return

    libres = 0
    for h in range(len(horarios)):
        if cita_mascota[h] == "":
            libres += 1
    if libres == 0:
        print("Aviso: no hay horarios libres.")
        return

    print("\nServicios disponibles:")
    for s in range(len(servicios)):
        print("  ", s + 1, "-", servicios[s], formato_pesos(precios[s]))
    servicio = pedir_entero("Elija el servicio (1-3): ", 1, len(servicios)) - 1

    print("\nHorarios:")
    for h in range(len(horarios)):
        if cita_mascota[h] == "":
            print("  ", h + 1, "-", horarios[h], "(LIBRE)")
        else:
            print("  ", h + 1, "-", horarios[h], "(OCUPADO)")
    horario = pedir_entero("Elija el horario (1-4, o 0 para cancelar): ", 0, len(horarios)) - 1
    while horario != -1 and cita_mascota[horario] != "":
        print("Aviso: el horario", horarios[horario], "ya está ocupado.")
        horario = pedir_entero("Elija otro horario (1-4, o 0 para cancelar): ", 0, len(horarios)) - 1
    if horario == -1:
        print("Agendamiento cancelado. No se guardó ninguna cita.")
        return

    adicional = pedir_costo_adicional("Costo adicional (0 si no hay): ")

    cita_mascota[horario] = nombres[pos]
    cita_servicio[horario] = servicio
    cita_adicional[horario] = adicional

    print("\nCita agendada correctamente:")
    mostrar_datos_cita(horario, "ACTIVA")


def mostrar_agenda():
    print("\n--- AGENDA DEL DÍA ---")
    ocupados = 0
    for h in range(len(horarios)):
        print("\n----------------------------------------")
        if cita_mascota[h] == "":
            print("   Horario:", horarios[h])
            print("   Estado: LIBRE")
        else:
            ocupados += 1
            mostrar_datos_cita(h, "ACTIVA")
    print("\nHorarios ocupados:", ocupados, "| Horarios libres:", len(horarios) - ocupados)


def modificar_responsable():
    print("\n--- MODIFICAR RESPONSABLE ---")
    if len(nombres) == 0:
        print("Aviso: todavía no hay mascotas registradas.")
        return
    print("Mascotas registradas:")
    mostrar_lista_corta()
    nombre = pedir_texto("\nNombre de la mascota: ")
    pos = buscar_mascota(nombre)
    if pos == -1:
        print("Aviso: la mascota", nombre, "no está registrada.")
        return
    anterior = responsables[pos]
    print("ANTES -> Mascota:", nombres[pos], "| Responsable:", anterior)
    nuevo = pedir_texto("Nuevo responsable: ")
    responsables[pos] = nuevo
    print("DESPUÉS -> Mascota:", nombres[pos], "| Responsable:", responsables[pos])
    print("\nResponsable anterior:", anterior)
    print("Responsable nuevo:", nuevo)


def cancelar_cita():
    print("\n--- CANCELAR CITA ---")
    activas = 0
    for h in range(len(horarios)):
        if cita_mascota[h] != "":
            activas += 1
    if activas == 0:
        print("No hay citas activas para cancelar.")
        return

    print("Citas activas:")
    for k in range(len(horarios)):
        if cita_mascota[k] != "":
            print("   -", cita_mascota[k], "|", horarios[k], "|", servicios[cita_servicio[k]])
    nombre = pedir_texto("\nNombre de la mascota con la cita a cancelar: ")
    if buscar_mascota(nombre) == -1:
        print("Aviso: la mascota", nombre, "no está registrada.")
        return
    h = buscar_cita_de_mascota(nombre)
    if h == -1:
        print("Aviso: esa mascota no tiene una cita activa.")
        return

    print("\nCita encontrada:")
    mostrar_datos_cita(h, "ACTIVA")
    print("\n1. Sí, cancelar la cita")
    print("2. No, conservarla")
    decision = pedir_entero("Elija una opción (1-2): ", 1, 2)
    if decision == 2:
        print("La cita no se canceló. Sigue ACTIVA.")
        return

    print("\nESTADO ANTES:")
    mostrar_estado_horarios()

    mascota_cancelada = cita_mascota[h]
    horario_cancelado = horarios[h]
    cita_mascota[h] = ""
    cita_servicio[h] = -1
    cita_adicional[h] = 0.0

    print("\nESTADO DESPUÉS:")
    mostrar_estado_horarios()

    print("\nEstado anterior de la cita de", mascota_cancelada, ": ACTIVA")
    print("Estado nuevo de la cita de", mascota_cancelada, ": CANCELADA")
    print("Horario liberado:", horario_cancelado, "(ya se puede volver a usar)")


def mostrar_resumen():
    print("\n--- RESUMEN ---")
    activas = 0
    total = 0.0
    cantidad_servicio = [0, 0, 0]
    libres = []

    for h in range(len(horarios)):
        if cita_mascota[h] == "":
            libres.append(horarios[h])
        else:
            activas += 1
            total += costo_total(h)
            cantidad_servicio[cita_servicio[h]] += 1

    print("Citas activas:", activas)
    print("Horarios libres:", len(libres))
    if len(libres) > 0:
        print("   Disponibles:", ", ".join(libres))
    print("Total estimado de las citas activas:", formato_pesos(total))
    print("Cantidad de citas por servicio:")
    for s in range(len(servicios)):
        print("   ", servicios[s], ":", cantidad_servicio[s])


print("=" * 40)
print("   VETERINARIA - SISTEMA DE CITAS")
print("=" * 40)

opcion = 0
while opcion != 8:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Registrar mascota")
    print("2. Consultar mascotas")
    print("3. Agendar cita")
    print("4. Mostrar agenda")
    print("5. Modificar responsable")
    print("6. Cancelar cita")
    print("7. Resumen")
    print("8. Salir")
    opcion = pedir_entero("Elija una opción (1-8): ", 1, 8)

    if opcion == 1:
        registrar_mascota()
        pausa()
    elif opcion == 2:
        consultar_mascotas()
    elif opcion == 3:
        agendar_cita()
        pausa()
    elif opcion == 4:
        mostrar_agenda()
        pausa()
    elif opcion == 5:
        modificar_responsable()
        pausa()
    elif opcion == 6:
        cancelar_cita()
        pausa()
    elif opcion == 7:
        mostrar_resumen()
        pausa()
    else:
        print("\nGracias por usar el sistema. ¡Hasta pronto!")