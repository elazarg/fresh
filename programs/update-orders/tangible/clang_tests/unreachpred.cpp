  void target(bool Foo) {
    bool Bar = false;
    if (Foo)
      Bar = Foo;
    else
      __builtin_unreachable();
    (void)0;
  }
