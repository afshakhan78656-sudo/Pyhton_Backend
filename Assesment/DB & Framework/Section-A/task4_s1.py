class DiskWriteError(Exception):
    pass

try:
    f = open("orders_log.txt", "a")
    f.write("Order ID: 101, Amount: 500\n")

except OSError as e:
    raise DiskWriteError("Unable to write order details") from e

finally:
    if 'f' in locals():
        f.close()

print("Program completed")