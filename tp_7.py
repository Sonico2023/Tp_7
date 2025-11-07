# --------------------------------------------
# TP7 - Programación Orientada a Objetos (POO)
# --------------------------------------------

# --- Ejercicio 1 ---
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


# --- Ejercicio 2 ---
class Mate:
    def __init__(self, n):
        self.n = n
        self.cebadas_restantes = n
        self.lleno = False

    def cebar(self):
        if self.lleno:
            raise Exception("¡Cuidado! ¡Te quemaste!")
        self.lleno = True

    def beber(self):
        if not self.lleno:
            raise Exception("¡El mate está vacío!")
        self.lleno = False
        if self.cebadas_restantes > 0:
            self.cebadas_restantes -= 1
        else:
            print("Advertencia: el mate está lavado.")


# --- Ejercicio 3 ---
class Corcho:
    def __init__(self, bodega):
        self.bodega = bodega


class Botella:
    def __init__(self, corcho):
        self.corcho = corcho


class Sacacorchos:
    def __init__(self):
        self.corcho = None

    def destapar(self, botella):
        if botella.corcho is None:
            raise Exception("La botella ya está destapada.")
        if self.corcho is not None:
            raise Exception("El sacacorchos ya tiene un corcho.")
        self.corcho = botella.corcho
        botella.corcho = None
        print("Botella destapada correctamente.")

    def limpiar(self):
        if self.corcho is None:
            raise Exception("No hay corcho para limpiar.")
        self.corcho = None
        print("Sacacorchos limpio.")


# --- Ejercicio 4 ---
class Restaurante:
    def __init__(self, nombre, tipo_comida):
        self.nombre = nombre
        self.tipo_comida = tipo_comida

    def describir_restaurante(self):
        print(f"Restaurante: {self.nombre}, Tipo: {self.tipo_comida}")

    def abrir_restaurante(self):
        print(f"El restaurante {self.nombre} está ahora abierto.")


class Heladeria(Restaurante):
    def __init__(self, nombre, tipo_comida, sabores):
        super().__init__(nombre, tipo_comida)
        self.sabores = sabores

    def mostrar_sabores(self):
        print("Sabores disponibles:")
        for sabor in self.sabores:
            print("-", sabor)


# --- Ejercicio 5 ---
class Personaje:
    def __init__(self, vida, posicion, velocidad):
        self.vida = vida
        self.posicion = posicion
        self.velocidad = velocidad

    def recibir_ataque(self, daño):
        self.vida -= daño
        if self.vida <= 0:
            raise Exception("El personaje ha muerto.")

    def mover(self, direccion):
        self.posicion += self.velocidad * direccion
        print(f"El personaje se movió a la posición {self.posicion}.")


class Soldado(Personaje):
    def __init__(self, vida, posicion, velocidad, ataque):
        super().__init__(vida, posicion, velocidad)
        self.ataque = ataque

    def atacar(self, otro):
        print("El soldado ataca con", self.ataque, "de daño.")
        otro.recibir_ataque(self.ataque)


class Campesino(Personaje):
    def __init__(self, vida, posicion, velocidad, cosecha):
        super().__init__(vida, posicion, velocidad)
        self.cosecha = cosecha

    def cosechar(self):
        print(f"El campesino cosechó {self.cosecha} unidades.")
        return self.cosecha


# --- Ejercicio 6 ---
class Usuario:
    def __init__(self, nombre, apellido, edad, email):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.email = email

    def describir_usuario(self):
        print(f"Usuario: {self.nombre} {self.apellido}, Edad: {self.edad}, Email: {self.email}")

    def saludar_usuario(self):
        print(f"Hola {self.nombre}, ¡bienvenido!")


# --- Ejercicio 7 ---
class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("Privilegios del administrador:")
        for p in self.privilegios:
            print("-", p)


# --- Ejercicio 8 ---
class Privilegios:
    def __init__(self, privilegios):
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("Privilegios:")
        for p in self.privilegios:
            print("-", p)


class Admin2(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = Privilegios(privilegios)


# --- Ejercicio 9 ---
# (Simulación de importación)
def probar_restaurante():
    mi_restaurante = Restaurante("La Buena Mesa", "Comida Casera")
    mi_restaurante.describir_restaurante()
    mi_restaurante.abrir_restaurante()


# --- Ejercicio 10 ---
def probar_heladeria():
    mi_heladeria = Heladeria("Helados Ricos", "Postres", ["Vainilla", "Chocolate", "Frutilla"])
    mi_heladeria.describir_restaurante()
    mi_heladeria.mostrar_sabores()


# --- Pruebas automáticas ---
if __name__ == "__main__":
    print("=== PRUEBAS TP7 ===")
    # Ejercicio 1
    r = Rectangulo(5, 3)
    print("Área del rectángulo:", r.area())

    # Ejercicio 4 y 10
    probar_restaurante()
    probar_heladeria()

    # Ejercicio 6 y 7
    u1 = Usuario("Leandro", "Delgado", 15, "lean@mail.com")
    u1.describir_usuario()
    u1.saludar_usuario()

    a1 = Admin("Sofía", "Pérez", 20, "sofi@mail.com",
               ["Puede borrar post", "Puede banear usuarios"])
    a1.mostrar_privilegios()

    # Ejercicio 8
    admin2 = Admin2("Juan", "García", 25, "juan@mail.com",
                    ["Puede agregar usuarios", "Puede cambiar permisos"])
    admin2.privilegios.mostrar_privilegios()

    print("=== FIN DE LAS PRUEBAS ===")
