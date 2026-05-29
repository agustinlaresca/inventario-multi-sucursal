import csv
import os

ARCHIVO = "inventario.csv"
MINIMO = 5


def cargar():
    if not os.path.exists(ARCHIVO):
        return [], []
    with open(ARCHIVO, newline="", encoding="utf-8") as f:
        filas = list(csv.reader(f))
    if not filas:
        return [], []
    prods = filas[0][1:]
    sucs = []
    for fila in filas[1:]:
        sucs.append((fila[0], [int(x) for x in fila[1:]]))
    return prods, sucs


def guardar(prods, sucs):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([""] + prods)
        for nombre, stock in sucs:
            w.writerow([nombre] + stock)


def mostrar(prods, sucs):
    if not sucs:
        print("No hay datos.")
        return
    col = 14
    header = "Sucursal".ljust(col) + "".join(p.ljust(col) for p in prods)
    print(header)
    print("-" * len(header))
    for nombre, stock in sucs:
        print(nombre.ljust(col) + "".join(str(s).ljust(col) for s in stock))


def nueva_suc(prods, sucs):
    nombre = input("Nombre sucursal: ").strip()
    for s, _ in sucs:
        if s == nombre:
            print("Ya existe.")
            return
    stock = []
    for p in prods:
        while True:
            val = input(f"  Stock {p}: ").strip()
            if val.isdigit():
                stock.append(int(val))
                break
            print("  Solo numeros.")
    sucs.append((nombre, stock))
    print("Listo.")


def nuevo_prod(prods, sucs):
    nombre = input("Nombre producto: ").strip()
    if nombre in prods:
        print("Ya existe.")
        return
    prods.append(nombre)
    for i, (suc, stock) in enumerate(sucs):
        while True:
            val = input(f"  Stock en {suc}: ").strip()
            if val.isdigit():
                stock.append(int(val))
                break
            print("  Solo numeros.")
        sucs[i] = (suc, stock)
    print("Listo.")


def actualizar(prods, sucs):
    if not sucs or not prods:
        print("No hay datos.")
        return
    suc = input("Sucursal: ").strip()
    idx_s = next((i for i, (n, _) in enumerate(sucs) if n == suc), -1)
    if idx_s == -1:
        print("No encontrada.")
        return
    prod = input("Producto: ").strip()
    if prod not in prods:
        print("No encontrado.")
        return
    idx_p = prods.index(prod)
    while True:
        val = input(f"Nuevo stock: ").strip()
        if val.isdigit():
            break
        print("Solo numeros.")
    nombre, stock = sucs[idx_s]
    stock[idx_p] = int(val)
    sucs[idx_s] = (nombre, stock)
    print("Actualizado.")


def alertas(prods, sucs):
    ok = True
    for nombre, stock in sucs:
        for i, cant in enumerate(stock):
            if cant < MINIMO:
                print(f"  ALERTA {prods[i]} en {nombre}: {cant} unidades")
                ok = False
    if ok:
        print("Todo en orden.")


def reporte(prods, sucs):
    if not sucs:
        print("No hay datos.")
        return
    print("\nPor producto:")
    for i, p in enumerate(prods):
        print(f"  {p}: {sum(s[i] for _, s in sucs)}")
    print("\nPor sucursal:")
    for nombre, stock in sucs:
        print(f"  {nombre}: {sum(stock)}")
    print(f"\n  Total: {sum(sum(s) for _, s in sucs)}")


def buscar(prods, sucs):
    term = input("Buscar: ").strip().lower()
    res = [p for p in prods if term in p.lower()]
    if not res:
        print("Sin resultados.")
        return
    for p in res:
        idx = prods.index(p)
        print(f"\n{p}")
        for nombre, stock in sucs:
            print(f"  {nombre}: {stock[idx]}")


def menu():
    prods, sucs = cargar()
    running = True
    while running:
        print("\n== INVENTARIO ==")
        print("  1. Ver tabla")
        print("  2. Nueva sucursal")
        print("  3. Nuevo producto")
        print("  4. Actualizar stock")
        print("  5. Alertas")
        print("  6. Reporte")
        print("  7. Buscar")
        print("  8. Guardar y salir")
        op = input("> ").strip()
        if op == "1": mostrar(prods, sucs)
        elif op == "2": nueva_suc(prods, sucs)
        elif op == "3": nuevo_prod(prods, sucs)
        elif op == "4": actualizar(prods, sucs)
        elif op == "5": alertas(prods, sucs)
        elif op == "6": reporte(prods, sucs)
        elif op == "7": buscar(prods, sucs)
        elif op == "8":
            guardar(prods, sucs)
            print("Guardado.")
            running = False
        else:
            print("Opcion invalida.")


menu()
