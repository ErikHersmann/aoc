from helper import problem_data



def part_1(d):
    data = "".join([bin(int(c, 16))[2:].zfill(4) for c in d])
    version = data[:3]
    type_id = data[3:6]
    version = int(version, 2)
    match version:
        case 4:
            # literal value
            pass
        case _:
            # operator
            pass
    pass
    

part_1("D2FE28")
assert part_1("8A004A801A8002F478") == 16
assert part_1("620080001611562C8802118E34") == 12
assert part_1("C0015000016115A2E0802F182340") == 23
assert part_1("A0016C880162017C3686B18A3D4780") == 31