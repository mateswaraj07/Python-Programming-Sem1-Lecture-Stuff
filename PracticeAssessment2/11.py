"""practice task (4 marks)
Create a program for a Food Delivery System.
Requirements:
1. Import asyncio.
2. Create an asynchronous function deliver_order(order_id).
3. Print "Delivering Order" with the order ID.
4. Use await asyncio.sleep(3).
5. Print "Order Delivered" with the order ID.
6. Create a main() function that processes orders 101, 102 and 103 together using asyncio.gather().
7. Run it using asyncio.run(main())."""
import asyncio
async def deliver_order(order_id):
    print("Delivering Order: ",order_id)
    await asyncio.sleep(3)
    print("Delivered Order: ",order_id)

async def main():
    await asyncio.gather(
        deliver_order(101),
        deliver_order(102),
        deliver_order(103)
    )
asyncio.run(main())