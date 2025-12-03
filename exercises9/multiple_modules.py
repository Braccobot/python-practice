import only_admin as oa
admin = oa.Admin('mario', 'mario')
privileges = oa.Privileges(['lol'])
user = oa.User('luigi', 'mario')

admin.privileges.show_privileges()
privileges.show_privileges()
user.describe_user()