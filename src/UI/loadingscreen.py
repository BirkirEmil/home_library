


import time

class LoadingScreenUI:
    closedBook0: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \            \
         \ \            \
          \ \            \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook1: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \            \
        \ \            \
          \ \ l          \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook2: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \            \
         \ \            \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook3: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \            \
         \ \     a      \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook4: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \            \
         \ \     ad     \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook5: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \         i  \
         \ \     ad     \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook6: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \         in \
         \ \     ad     \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    closedBook7: list[str] = r"""
                _.-"\
            _.-'     \
         ,-'          \
        ( \         ing\
         \ \     ad     \
          \ \ lo         \
           \ \         _.-;
            \ \    _.-'   :
             \ \,-'    _.-'
              \(   _.-'
               `--'
    """

    openBook: list[str] = r"""
          _.--._  _.--._
    ,-=.-":;:;:;\':;:;:;"-._
    \\\:;:;:;:;:;\:;:;:;:;:;\
     \\\:;:;:;:;:;\:;:;:;:;:;\
      \\\:;:;:;:;:;\:;:;:;:;:;\
       \\\:;:;:;:;:;\:;::;:;:;:\
        \\\;:;::;:;:;\:;:;:;::;:\
         \\\;;:;:_:--:\:_:--:_;:;\
          \\\_.-"      :      "-._\
           \`_..--""--.;.--""--.._=>
            "
    """

    print(closedBook0)
    time.sleep(0.2)
    print(closedBook1)
    time.sleep(0.2)
    print(closedBook2)
    time.sleep(0.2)
    print(closedBook3)
    time.sleep(0.2)
    print(closedBook4)
    time.sleep(0.2)
    print(closedBook5)
    time.sleep(0.2)
    print(closedBook6)
    time.sleep(0.2)
    print(closedBook7)
    time.sleep(0.4)
    print(openBook)