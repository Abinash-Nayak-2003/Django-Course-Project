from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from onlinestore.models import Product
from onlinestore.serializers import ProductSerializer
import pandas as pd


@receiver(post_save, sender=Product)
def product_backup(sender, instance, created, **kwargs):
    print("saving happend on product")
    if created:
        print(f"New product created: {instance.name}, backing up data...")
        # taking the backup after everytime we receive a new product
        # query_obj = Product.objects.all()
        # json_data = ProductSerializer(query_obj, many=True)
        # df = pd.DataFrame(json_data.data)
        # print(df.shape)
        # df.to_csv("product_backup.csv", index=False)

        # alternatively, appending only the new record to the csv
        json_data = ProductSerializer(instance)
        df = pd.DataFrame([json_data.data])
        # appending the data into existing csv
        df.to_csv("product_backup.csv", mode="a", header=False, index=False)
        print("Backup completed.")
    else:
        json_data = ProductSerializer(instance)
        df = pd.DataFrame([json_data.data])
        # appending the data into existing csv
        df.to_csv("product_backup.csv", mode="a", header=False, index=False)
        print("Backup completed.")
