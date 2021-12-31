from triencoder.encodingpack.unit import Unit


def test_unit():
    u = Unit(3)
    for i in range(3 ** 10):
        data = u.num_to_data(i, 12)
        n = u.data_to_num(data)
        assert n == i
