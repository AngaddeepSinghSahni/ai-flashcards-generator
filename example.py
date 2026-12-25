from schema import Flashcard, StudySummary

# A saved example, so visitors can see the output straight away without calling the API
EXAMPLE = StudySummary(
    key_concepts=[
        "The rank of a matrix is the number of pivots in its row echelon form.",
        "The nullity is the dimension of the null space, which equals the number of free columns.",
        "Rank-nullity theorem: rank plus nullity equals the number of columns.",
    ],
    flashcards=[
        Flashcard(
            question="What does the rank-nullity theorem say about an m x n matrix?",
            answer="Its rank plus its nullity equals n, the number of columns.",
        ),
        Flashcard(
            question="A 3 x 5 matrix has rank 3. What is its nullity?",
            answer="2, because 5 - 3 = 2.",
        ),
        Flashcard(
            question="When are the columns of a matrix linearly independent?",
            answer="When every column has a pivot, so the nullity is 0.",
        ),
    ],
)
