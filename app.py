from flask import Flask, render_template, request
import time

app = Flask(__name__)

# Bubble Sort
def bubble_sort(arr):
    start = time.time()
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return time.time() - start

# Merge Sort
def merge_sort(arr):
    start = time.time()

    def mergeSort(a):
        if len(a) > 1:
            mid = len(a)//2
            L = a[:mid]
            R = a[mid:]

            mergeSort(L)
            mergeSort(R)

            i = j = k = 0
            while i < len(L) and j < len(R):
                if L[i] < R[j]:
                    a[k] = L[i]
                    i += 1
                else:
                    a[k] = R[j]
                    j += 1
                k += 1

            while i < len(L):
                a[k] = L[i]
                i += 1
                k += 1

            while j < len(R):
                a[k] = R[j]
                j += 1
                k += 1

    mergeSort(arr)
    return time.time() - start


@app.route('/', methods=['GET', 'POST'])
def index():
    bubble_time = None
    merge_time = None
    sorted_numbers = ""

    if request.method == 'POST':
        input_data = request.form['numbers']
        numbers = list(map(int, input_data.split()))

        bubble_time = bubble_sort(numbers.copy())

        sorted_arr = numbers.copy()
        merge_time = merge_sort(sorted_arr)

        sorted_numbers = " ".join(map(str, sorted_arr))

    return render_template(
        'index.html',
        bubble=bubble_time,
        merge=merge_time,
        sorted_numbers=sorted_numbers
    )


if __name__ == '__main__':
    app.run(debug=True)