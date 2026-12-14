# Update orders / tangible / clang tidy real / tests

1. The reduced body-first and exit-first fixtures exchange an optional-access warning across Clang 18 and 19. Preserving both forms makes the change observable in a regression test. [t9_fz118_exitfirst.cpp](t9_fz118_exitfirst.cpp) · [hand_tests.txt](../out/hand_tests.txt)
