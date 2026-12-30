import threading


def main():
    print("Inside main: ", threading.get_ident())   #identity of thread (here main thread)


if __name__ == "__main__":
    main()