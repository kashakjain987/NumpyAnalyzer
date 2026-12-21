
import numpy as np


class DataAnalytics:

    # Constructor
    def __init__(self):
        self.__array = None

    # Private method
    def __check_array(self):
        if self.__array is None:
            print("Please create an array first!")
            return False
        return True

    # Private display method
    def __display_array(self):
        print("\nCurrent Array:")
        print(self.__array)

    # Class method
    @classmethod
    def project_name(cls):
        return "NumPy Analyzer"

    # Static method
    @staticmethod
    def display_message(message):
        print(message)

    # 1. Array Creation
    def create_array(self):

        print("\n--- CREATE NUMPY ARRAY ---")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                size = int(input("Enter number of elements: "))

                if size <= 0:
                    print("Size must be positive.")
                    return

                elements = list(map(float, input(
                    f"Enter {size} elements separated by space: "
                ).split()))

                if len(elements) != size:
                    print("Incorrect number of elements.")
                    return

                self.__array = np.array(elements)

            elif choice == 2:
                rows = int(input("Enter number of rows: "))
                cols = int(input("Enter number of columns: "))

                if rows <= 0 or cols <= 0:
                    print("Dimensions must be positive.")
                    return

                elements = list(map(float, input(
                    f"Enter {rows * cols} elements: "
                ).split()))

                if len(elements) != rows * cols:
                    print("Incorrect number of elements.")
                    return

                self.__array = np.array(elements).reshape(rows, cols)

            elif choice == 3:
                depth = int(input("Enter depth: "))
                rows = int(input("Enter rows: "))
                cols = int(input("Enter columns: "))

                if depth <= 0 or rows <= 0 or cols <= 0:
                    print("Dimensions must be positive.")
                    return

                elements = list(map(float, input(
                    f"Enter {depth * rows * cols} elements: "
                ).split()))

                if len(elements) != depth * rows * cols:
                    print("Incorrect number of elements.")
                    return

                self.__array = np.array(elements).reshape(
                    depth, rows, cols
                )

            else:
                print("Invalid choice!")
                return

            print("\nArray created successfully!")
            self.__display_array()

            print("Array Dimensions:", self.__array.ndim)
            print("Array Shape:", self.__array.shape)
            print("Array Size:", self.__array.size)

        except ValueError:
            print("Invalid input! Enter numeric values.")

    # 2. Indexing and Slicing
    def indexing_slicing(self):

        if not self.__check_array():
            return

        print("\n--- INDEXING AND SLICING ---")
        print("1. Indexing")
        print("2. Slicing")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:

                print("Array dimensions:", self.__array.ndim)

                indices = input(
                    "Enter indices separated by commas: "
                )

                index_tuple = tuple(
                    int(x.strip()) for x in indices.split(",")
                )

                if len(index_tuple) != self.__array.ndim:
                    print("Incorrect number of indices.")
                    return

                print("Selected Element:",
                      self.__array[index_tuple])

            elif choice == 2:

                print("Enter slice ranges in start:end format.")
                print("Example: 0:2,1:3")

                ranges = input("Enter slicing ranges: ").split(",")

                if len(ranges) != self.__array.ndim:
                    print("Incorrect number of ranges.")
                    return

                slices = []

                for item in ranges:
                    parts = item.strip().split(":")

                    if len(parts) != 2:
                        print("Invalid slice format.")
                        return

                    start = int(parts[0]) if parts[0].strip() else None
                    end = int(parts[1]) if parts[1].strip() else None

                    slices.append(slice(start, end))

                print("\nSliced Array:")
                print(self.__array[tuple(slices)])

            else:
                print("Invalid choice!")

        except (ValueError, IndexError):
            print("Invalid index or slicing range.")

    # 3. Mathematical Operations
    def mathematical_operations(self):

        if not self.__check_array():
            return

        print("\nMATHEMATICAL OPERATIONS")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")

        try:
            choice = int(input("Enter your choice: "))

            if choice not in range(1, 7):
                print("Invalid choice!")
                return

            if choice in (5, 6):

                if choice == 5 and self.__array.ndim == 1:
                    size = self.__array.size

                    elements = list(map(float, input(
                        f"Enter {size} elements: "
                    ).split()))

                    if len(elements) != size:
                        print("Incorrect number of elements.")
                        return

                    second_array = np.array(elements)

                elif choice == 6 and self.__array.ndim == 2:
                    rows = self.__array.shape[1]

                    cols = int(input(
                        f"Enter columns for second matrix "
                        f"(rows must be {rows}): "
                    ))

                    if cols <= 0:
                        print("Columns must be positive.")
                        return

                    elements = list(map(float, input(
                        f"Enter {rows * cols} elements: "
                    ).split()))

                    if len(elements) != rows * cols:
                        print("Incorrect number of elements.")
                        return

                    second_array = np.array(elements).reshape(
                        rows, cols
                    )

                else:
                    print(
                        "Dot product requires 1D arrays; "
                        "matrix multiplication requires 2D arrays."
                    )
                    return

                result = np.dot(self.__array, second_array)

                print("\nOriginal Array:")
                print(self.__array)
                print("\nSecond Array:")
                print(second_array)
                print("\nResult:")
                print(result)
                return

            elements = list(map(float, input(
                f"Enter {self.__array.size} elements "
                "for second array: "
            ).split()))

            if len(elements) != self.__array.size:
                print("Incorrect number of elements.")
                return

            second_array = np.array(elements).reshape(
                self.__array.shape
            )

            if choice == 1:
                result = np.add(self.__array, second_array)
                name = "Addition"

            elif choice == 2:
                result = np.subtract(self.__array, second_array)
                name = "Subtraction"

            elif choice == 3:
                result = np.multiply(self.__array, second_array)
                name = "Multiplication"

            else:
                if np.any(second_array == 0):
                    print("Division by zero is not allowed.")
                    return

                result = np.divide(self.__array, second_array)
                name = "Division"

            print("\nOriginal Array:")
            print(self.__array)
            print("\nSecond Array:")
            print(second_array)
            print(f"\nResult of {name}:")
            print(result)

        except ValueError:
            print("Invalid input! Enter numeric values.")

    # 4. Combine and Split Arrays
    def combine_split(self):

        if not self.__check_array():
            return

        print("\n--- COMBINE OR SPLIT ARRAYS ---")
        print("1. Combine Arrays")
        print("2. Split Array")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:

                elements = list(map(float, input(
                    f"Enter {self.__array.size} elements "
                    "for second array: "
                ).split()))

                if len(elements) != self.__array.size:
                    print("Incorrect number of elements.")
                    return

                second_array = np.array(elements).reshape(
                    self.__array.shape
                )

                if self.__array.ndim == 1:
                    result = np.concatenate(
                        (self.__array, second_array)
                    )
                else:
                    result = np.concatenate(
                        (self.__array, second_array), axis=0
                    )

                print("\nOriginal Array:")
                print(self.__array)
                print("\nSecond Array:")
                print(second_array)
                print("\nCombined Array:")
                print(result)

            elif choice == 2:

                print("Array Shape:", self.__array.shape)

                axis = int(input(
                    f"Enter axis (0 to {self.__array.ndim - 1}): "
                ))

                if axis < 0 or axis >= self.__array.ndim:
                    print("Invalid axis.")
                    return

                sections = int(input("Enter number of parts: "))

                if sections <= 0:
                    print("Number of parts must be positive.")
                    return

                result = np.array_split(
                    self.__array, sections, axis=axis
                )

                print("\nSplit Arrays:")

                for i, part in enumerate(result, 1):
                    print(f"Part {i}:")
                    print(part)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Invalid input.")

    # 5. Search, Sort and Filter
    def search_sort_filter(self):

        if not self.__check_array():
            return

        print("\n--- SEARCH, SORT AND FILTER ---")
        print("1. Search")
        print("2. Sort Ascending")
        print("3. Sort Descending")
        print("4. Filter")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:

                value = float(input("Enter value to search: "))

                positions = np.argwhere(self.__array == value)

                if positions.size > 0:
                    print("Value found at indices:")
                    print(positions)
                else:
                    print("Value not found.")

            elif choice == 2:

                result = np.sort(
                    self.__array, axis=None
                ).reshape(self.__array.shape)

                print("\nAscending Order:")
                print(result)

            elif choice == 3:

                result = np.sort(
                    self.__array, axis=None
                )[::-1].reshape(self.__array.shape)

                print("\nDescending Order:")
                print(result)

            elif choice == 4:

                print("\nChoose filtering condition:")
                print("1. Greater than")
                print("2. Less than")
                print("3. Equal to")
                print("4. Greater than or equal to")
                print("5. Less than or equal to")
                print("6. Not equal to")

                condition = int(input("Enter condition: "))
                value = float(input("Enter comparison value: "))

                if condition == 1:
                    result = self.__array[self.__array > value]

                elif condition == 2:
                    result = self.__array[self.__array < value]

                elif condition == 3:
                    result = self.__array[self.__array == value]

                elif condition == 4:
                    result = self.__array[self.__array >= value]

                elif condition == 5:
                    result = self.__array[self.__array <= value]

                elif condition == 6:
                    result = self.__array[self.__array != value]

                else:
                    print("Invalid condition.")
                    return

                print("\nFiltered Array:")
                print(result)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Invalid input.")

    # 6. Aggregates and Statistical Functions
    def aggregates_statistics(self):

        if not self.__check_array():
            return

        print("\nAGGREGATES AND STATISTICS")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")
        print("9. Correlation Coefficient")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                print("Sum:", np.sum(self.__array))

            elif choice == 2:
                print("Mean:", np.mean(self.__array))

            elif choice == 3:
                print("Median:", np.median(self.__array))

            elif choice == 4:
                print("Standard Deviation:",
                      np.std(self.__array))

            elif choice == 5:
                print("Variance:", np.var(self.__array))

            elif choice == 6:
                print("Minimum:", np.min(self.__array))

            elif choice == 7:
                print("Maximum:", np.max(self.__array))

            elif choice == 8:

                percentile = float(input(
                    "Enter percentile (0-100): "
                ))

                if not 0 <= percentile <= 100:
                    print("Percentile must be between 0 and 100.")
                    return

                print(
                    f"{percentile}th Percentile:",
                    np.percentile(self.__array, percentile)
                )

            elif choice == 9:

                elements = list(map(float, input(
                    f"Enter {self.__array.size} elements "
                    "for second array: "
                ).split()))

                if len(elements) != self.__array.size:
                    print("Incorrect number of elements.")
                    return

                second_array = np.array(elements)

                first = self.__array.flatten()

                if np.std(first) == 0 or np.std(second_array) == 0:
                    print("Correlation is undefined for constant arrays.")
                    return

                correlation = np.corrcoef(
                    first, second_array
                )[0, 1]

                print("Correlation Coefficient:", correlation)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Invalid input.")


# MAIN PROGRAM
def main():

    analyzer = DataAnalytics()

    
    print("WELCOME TO THE NUMPY ANALYZER!")


    while True:

        print("\nChoose an option:")
        print("1. Create a NumPy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Indexing and Slicing")
        print("7. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                analyzer.create_array()

            elif choice == 2:
                analyzer.mathematical_operations()

            elif choice == 3:
                analyzer.combine_split()

            elif choice == 4:
                analyzer.search_sort_filter()

            elif choice == 5:
                analyzer.aggregates_statistics()

            elif choice == 6:
                analyzer.indexing_slicing()

            elif choice == 7:
                DataAnalytics.display_message(
                    "\nThank you for using the NumPy Analyzer! Goodbye!"
                )
                break

            else:
                print("Invalid choice! Please enter 1 to 7.")

        except ValueError:
            print("Please enter a valid menu number.")


if __name__ == "__main__":
    main()
