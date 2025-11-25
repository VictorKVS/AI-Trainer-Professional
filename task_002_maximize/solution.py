def maximize_number(A: str, B: str) -> str:
    # превращаем цифры B в список и сортируем по убыванию
    pool = sorted([int(c) for c in B], reverse=True)

    A_list = list(A)

    p = 0  # указатель на текущую цифру из B

    # проходим по A слева направо
    for i in range(len(A_list)):
        if p < len(pool) and pool[p] > int(A_list[i]):
            A_list[i] = str(pool[p])
            p += 1  # цифру B можно использовать только один раз

    return "".join(A_list)
