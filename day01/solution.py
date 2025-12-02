def count_zeros_method1(rotations):
    """
    Méthode de la partie 1 :
    On compte le nombre de fois où la position finale d'une rotation est 0.
    """
    pos = 50
    count_zero = 0

    for direction, distance in rotations:
        if direction == 'R':
            pos = (pos + distance) % 100
        elif direction == 'L':
            pos = (pos - distance) % 100
        else:
            raise ValueError(f"Direction inconnue : {direction}")

        if pos == 0:
            count_zero += 1

    return count_zero


def count_zeros_method2(rotations):
    """
    Méthode 0x434C49434B (partie 2) :
    On compte toutes les fois où un CLIC fait arriver le cadran sur 0,
    pendant les rotations (y compris à la fin).
    """
    pos = 50
    count_zero_clicks = 0

    for direction, distance in rotations:
        # Combien de fois on passe sur 0 pendant cette rotation ?
        full_cycles = distance // 100
        rest = distance % 100

        if direction == 'R':
            # distance minimale pour atteindre 0 en tournant vers la droite
            dist_to_zero = (100 - pos) % 100
            if dist_to_zero == 0:
                dist_to_zero = 100
            zeros_this_rotation = full_cycles
            if rest >= dist_to_zero:
                zeros_this_rotation += 1

            pos = (pos + distance) % 100

        elif direction == 'L':
            # distance minimale pour atteindre 0 en tournant vers la gauche
            dist_to_zero = pos if pos != 0 else 100
            zeros_this_rotation = full_cycles
            if rest >= dist_to_zero:
                zeros_this_rotation += 1

            pos = (pos - distance) % 100

        else:
            raise ValueError(f"Direction inconnue : {direction}")

        count_zero_clicks += zeros_this_rotation

    return count_zero_clicks


def parse_input(lines):
    rotations = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        direction = line[0]
        distance = int(line[1:])
        rotations.append((direction, distance))
    return rotations


def main():
    import sys
    rotations = parse_input(sys.stdin)

    part1 = count_zeros_method1(rotations)
    part2 = count_zeros_method2(rotations)

    print("Partie 1 - mot de passe (fin de rotation = 0) :", part1)
    print("Partie 2 - mot de passe (tous les clics sur 0) :", part2)


if __name__ == "__main__":
    main()
