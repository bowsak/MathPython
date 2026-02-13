# Inportamos la libreria math para usar funciones matematicas
import math
# Inciamos la primera funcion
def Algebra():
    while True:
        print("Menu de Matematicas")
        print("1) Formula General")
        print("2) Igualacion")
        print("3) Regla de 3")
        print("otro numero) Regresar")
        opc=int(input())
        
        match opc:
            case 1:
                a=float(input("Ingrese el valor de la a: "))
                b=float(input("Ingrese el valor de la b: "))
                c=float(input("Ingrese el valor de Constante: "))
                Parte1=(b*b)-(4.0*a*c)
                Resultado=math.sqrt(Parte1)
                positivo= (-b+Resultado)/(2*a)
                negativo= (-b-Resultado)/(2*a)
                print(f"La solucion de la ecuacion cuadratica es {round(positivo,2)} y {round(negativo,2)}")
            case 2:
                x1= float(input("Ingrese el valor de x1: "))
                y1= float(input("Ingrese el valor de y1: "))
                r1= float(input("Ingrese el valor de r1: "))
                x2= float(input("Ingrese el valor de x2: "))
                y2= float(input("Ingrese el valor de y2: "))
                r2= float(input("Ingrese el valor de r2: "))
                x1= (-1)*x1
                x1= x1/y1*y2
                r1= (-1)*r1
                r1= r1/y1*y2
                rt= (r2+r1)/(x2+x1)
                print(f"El resultado es {round(rt,2)} y {round(r2-rt,2)}")
            case 3:
                num=float(input("Si el valor de la x es: "))
                num2=float(input("y el valor de la y es: "))
                num3=float(input("y el valor de la x2 es: "))
                num= (num*num3)/(num2)
                print(f"El resultado es {round(num,2)}")
            case _:
                break

# Iniciamos con la segunda funcion
def Geometria():
    while True:
        print("Menu de Geometria")
        print("1) Encontrar la hipotenusa")
        print("2) Funciones trigonometricas")
        print("3) Area de varias figuras")
        print("otro numero) Regresar")
        opc=int(input())
        match opc:
            case 1:
                a=float(input("Ingrese el valor de la a: "))
                b=float(input("Ingrese el valor de la b: "))
                c=math.sqrt((a*a)+(b*b))
                print("La hipotenusa es: ",c)
            case 2:
                F_Trigonometricas()
            case 3:
                F_Figuras()
            case _:
                break

# Creamos una funcion para trigonometria
def F_Trigonometricas():
    while(True):
        print("1) Seno")
        print("2) Coseno")
        print("3) Tangente")
        print("otro numero) Regresar")
        opc=int(input("Ingrese el valor de la opcion: "))
        match opc:
            case 1:
                a=float(input("Ingrese el valor del cateto opuesto: "))
                b=float(input("Ingrese el valor de la hipotenusa: "))
                print("El valor del seno es: ",(a/b))
            case 2:
                a=float(input("Ingrese el valor del cateto adyacente: "))
                b=float(input("Ingrese el valor de la hipotenusa: "))
                print("El valor del coseno es: ",(a/b))
            case 3:
                a=float(input("Ingrese el valor del cateto opuesto: "))
                b=float(input("Ingrese el valor del cateto adyacente: "))
                print("El valor de la tangente es: ",(a/b))
            case _:
                break

def F_Figuras():
    while(True):
        print("1) Rectangulo")
        print("2) Circulo")
        print("3) Poligono")
        print("otro numero) Regresar")
        opc=int(input("Ingrese el valor de la opcion: "))
        match opc:
            case 1:
                b=float(input("Ingrese el valor de la base: "))
                h=float(input("Ingrese el valor de la altura: "))
                print("El area del rectangulo es ",(b/h))
            case 2:
                r=float(input("Ingrese el valor del radio: "))
                area=math.pi*(r*r)
                print(f"El area del circulo es {round(area,2)}")
            case 3:
                numero_de_lados=int(input("Ingrese el valor del numero de lados: "))
                lado=float(input("Ingrese el valor del lado: "))
                apotema=float(input("Ingrese el valor del apotema: "))
                print("El area del poligono es ",((lado*numero_de_lados*apotema))/2)
            case _:
                break

# Iniciamos con la tercera funcion
def Fisica():
    while True:
        print("Menu de Fisica")
        print("1) Aceleracion")
        print("2) Caida libre")
        print("3) Calcular el tiempo y aceleracion de 2 trenes separados por una distancia dada")
        print("otro numero) Regresar")
        opc=int(input())
        match opc:
            case 1:
                distancia=float(input("ingrese la distancia: "))
                tiempo=float(input("ingrese el tiempo: "))
                print("La aceleracion es: ", round(distancia/tiempo,2)," m/s^2")
            case 2:
                altura=float(input("ingrese la altura: "))
                print("El objeto caera en: ",round(altura*9.81,2)," segundos")
            case 3:
                Encuentro_de_trenes()
            case _:
                break

def Encuentro_de_trenes():
    T2=float(input("ingrese la distancia (en metros) de separacion del segundo tren:"))
    AT2=float(input('ingrese la aceleracion del tren 2 en m/s2:'))
    DE=float(input('ingrese en que punto se encuentra el tren 1 con el tren 2 despues del punto de partida del tren 2 (en metros):'))
    #encontramos el punto de encuentro de los trenes
    DT=T2+DE
    #encontramos el tiempo de encuentro gracia al despeje de D=(VI*T)+1/2A*T2
    TT=math.sqrt(DE/(AT2/2))
    #encontramos la velocidad final del primer tren despejando D=(VF+VI/2)*T
    VFT1=(DT/TT)*2
    #encontramos la aceleracion del tren 1
    AT1=VFT1/TT
    #comprobamos
    DD=(AT1/2*(TT**2))
    #encontramos la velocidad final del segundo tren
    VFT2=(AT2*TT)
    print('El tiempo del encuentro es  de',TT,'segundos')
    print('Aceleracion del tren 1',AT1,'m/s2')
    print('La velocidad final del tren 1 es:',VFT1,'m/s')
    print('La velocidad final del tren 2 es:',VFT2,'m/s')
    print('Comprobamos los resultados ',DD,' segunda variable ',DT)

# Iniciamos con la cuarta funcion
def Calculo():
    while True:
        print("Menu de Calculo")
        print("1) Calculo Basico")
        print("2) Calculo de Combinaciones")
        print("3) Calculo de Probabilidad")
        print("otro numero) Regresar")
        opc=int(input())
        match opc:
            case 1:
                Calculo_Basico()
            case 2:
                Cantidad_de_eventos=int(input("Ingrese la cantidad de eventos: "))
                Cantidad_de_eventos_seleccionados=int(input("Ingrese la cantidad de eventos seleccionados: "))
                Respuesta= math.comb(Cantidad_de_eventos,Cantidad_de_eventos_seleccionados)
                print("La cantidad de combinaciones es: ",Respuesta)
            case 3:
                Calculo_de_Probabilidades()
            case _:
                break

# Iniciamos con la para calculo basico
def Calculo_Basico():
    while True:
            print("Menu de Calculo")
            print("1) Raiz cuadrada")
            print("2) Potencia")
            print("3) Logaritmo natural")
            print("otro numero) Regresar")
            opc=int(input())
            match opc:
                case 1:
                    num=int(input("ingrese el numero: "))
                    print("La raiz cuadrada es de:",round(math.sqrt(num),2))
                case 2:
                    base=float(input("ingrese la base: "))
                    exponente=float(input("ingrese el exponente: "))
                    print("La potencia es: ", round(base**exponente,2))
                case 3:
                    num=int(input("ingrese el numero: "))
                    print("El logaritmo natural es de:",round(math.log(num),2))
                case _:
                    break
                
#Creamos la funcion de Probabilidad
def Calculo_de_Probabilidades():
    opc=int(input("Cuantos eventos van a medir: "))
    contador=0
    CES_Totales=0
    for i in range(opc):
        CE=int(input("Ingrese la cantidad de eventos: "))
        CES=int(input("Ingrese la cantidad de eventos seleccionados: "))
        Combinacion= math.comb(CE, CES)
        CES_Totales+=CES
        contador+= Combinacion
    CE_Totales=int(input("Ingrese la cantidad de eventos totales: "))
    Combinacion_Total= math.comb(CE_Totales, CES_Totales)
    Resultado=round(contador/Combinacion_Total, 6)
    print("La probabilidad es: ", round((Resultado*100.0),2),"%")


# Creamos un menu para elegir que funcion queremos llamar
try:
    while True:
        print("Menu principal")
        print("1) Algebra")
        print("2) Geometria")
        print("3) Fisica")
        print("4) Calculo")
        print("Otro numero) Salir")
        opc=int(input())
        if opc==1:
            Algebra()
        elif opc==2:
            Geometria()
        elif opc==3:
            Fisica()
        elif opc==4:
            Calculo()
        else:
            print("Adios")
            break
except:
    print("Error en un tipo de dato")
