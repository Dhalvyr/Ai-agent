from functions.get_files_info import get_files_info
print("Result for current directoy:")
print(get_files_info("calculator", "."))
print("Result for 'pkg' directoy:")
print(get_files_info("calculator", "pkg"))
print("Result for '/bin' directory:")
print(get_files_info("calculator", "/bin"))
print("Result for '../' directory:")
print(get_files_info("calculator", "../"))