from databricks.sdk import WorkspaceClient

workspace = WorkspaceClient()

me = workspace.current_user.me()

print(me.user_name)



#local_file = "data/orders.csv"
#databricks_file = "/Volumes/retail/bronze/raw_files/orders.csv"
#
#w.files.upload_from(
#            databricks_file,
#                local_file,
#                    overwrite=True
#                    )
#
#print("Uploaded:", databricks_file)
