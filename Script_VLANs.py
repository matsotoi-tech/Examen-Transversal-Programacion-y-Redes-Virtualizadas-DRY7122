vlanNum = int(input("Ingrese el numero de la VLAN: "))
if vlanNum >= 1 and vlanNum <= 1005:
    print("Esta VLAN corresponde al rango normal.")
elif vlanNum >=1006 and vlanNum <= 4094:
    print("Esta VLAN corresponde al rango extendido.")
else:
    print("Esta VLAN no es valida.")