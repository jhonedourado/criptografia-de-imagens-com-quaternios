def multiplicacao(q1, q2):
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2

    w3 = w1*w2 - x1*x2 - y1*y2 - z1*z2
    x3 = w1*x2 + x1*w2 + y1*z2 - z1*y2
    y3 = w1*y2 - x1*z2 + y1*w2 + z1*x2
    z3 = w1*z2 + x1*y2 - y1*x2 +z1*w2

    q3 = [w3, x3, y3, z3]

    return q3

def conjugado(q):
    w, x, y, z = q

    q_conjugado = [w, -x, -y, -z]

    return q_conjugado

def rotacao(q, v):
    temp = multiplicacao(q, v)

    q_conjugado = conjugado(q)

    q_rotacionado = multiplicacao(temp, q_conjugado)

    return q_rotacionado
