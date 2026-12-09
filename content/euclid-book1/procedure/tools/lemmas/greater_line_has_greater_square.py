"""Lemma: the greater straight line has the greater square, proved from Book I (Book I never states it): `fact`
says the straight line BA is greater than CD. From BA cut off BE equal to CD (I.3); at E draw EK at right angles to
BA (I.11); the circle with centre B through A meets EK at P, so BP equals BA; the triangle BEP is right-angled at E,
so the square on BP is the squares on BE, EP (I.47), greater than the square on BE (the whole than its part). The
steps are solve.greater_square's."""


def greater_line_has_greater_square(t, fact, reason, at=None):
    """`at` names B (default an end the two lines share). Returns the step concluding the square on BA greater than
    the square on CD."""
    with t.use("lem:greater_line_has_greater_square", reason, inputs=[fact]):
        return greater_square(t, fact, at)
