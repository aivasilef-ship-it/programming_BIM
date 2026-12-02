# TODO Найдите количество книг, которое можно разместить на дискете
weight_one_symbol = 4
weight_one_str = weight_one_symbol * 25
weight_all_str_list = weight_one_str * 50
weight_all_str_book = weight_all_str_list * 100

volume_disk = 1.44 * 1024 * 1024

print("Количество книг, помещающихся на дискету:", int(volume_disk // weight_all_str_book))