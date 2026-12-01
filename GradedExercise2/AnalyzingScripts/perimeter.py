import csv

sizes = [
    # [1, 1],
    [2, 1],
    [2, 2],
    [4, 2],
    [4, 4],
    [8, 4],
    [8, 8],
    [16, 8],
]
csv_filename = "../Run10k/mpi_results.csv"
dic = dict()

with open(csv_filename, mode="r") as csv_file:
    reader = csv.reader(csv_file)
    for row in reader:
        dic[row[0]] = row

print()
print("Processes\tComm/Calc\tP/S")
for rank_x, rank_y in sizes:
    rows = 512 // rank_x
    cols = 512 // rank_y

    perimeter = 2 * (rows + cols)

    data = dic[str(rank_x*rank_y)]
    computation = float(data[2])
    communication = float(data[3])

    print(rank_x * rank_y, round(communication/computation, 3), round(perimeter /(rows * cols), 3), sep="\t")
