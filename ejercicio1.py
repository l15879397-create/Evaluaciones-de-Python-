#----------------------------------------
# SISTEMA DE REGISTRO ACADEMICO DE ESTUDIANTES
#BY: Lucho sin diaz
#----------------------------------------

registros =[]

#--------------------------------
#FUNCION PARA REGITRAR ESTUDIANTES
#--------------------------------
def registrar_estudiante():

    print("\n---REGISTRAR ESTUDIANTE---")

    nombre= input("ESCRIBA EL NOMBRE DEL ESTUDIANTE")
    edad = input("ESCRIBA LA EDAD DEL ESTUDIANTE")
    grado = input("ESCRIBA EL GRADO DEL ESTUDIANTE")
    notas = input("CUANTAS NOTAS VA AINGRESAR")

    registro=[nombre, edad, grado, notas]

    registros.append(registro)

    print("estudiante registrado correctamente./n")