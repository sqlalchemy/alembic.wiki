class MultipleMergeTest(DownIterateTest):
    def setUp(self):
        self.map = RevisionMap(
            lambda: [
                Revision('init', ()),
                Revision('a1', ('init',)),
                Revision('a2', ('a1',)),
                Revision('a3', ('a2',)),
                Revision('a4', ('a3',)),
                Revision('a5', ('a4',)),
                Revision('a6', ('a5',)),
                Revision('a7', ('a6',)),
                Revision('a8', ('a7',)),

                Revision('p1', ('init',)),
                Revision('p2', ('p1',)),
                Revision('p3', ('p2',)),
                Revision('merge_a5_p3', ('p3', 'a5')),
                Revision('p4', ('merge_a5_p3',)),
                Revision('p5', ('p4',)),
                Revision('merge_a8_p5', ('p5', 'a8')),
            ]
        )

    def test_heads_to_base(self):
        self._assert_iteration(
            "heads", "base",
            [
                'merge_a8_p5',
                    'p5', 'p4',
                    'a8', 'a7', 'a6', 'a5',
                'merge_a5_p3',
                    'p3', 'p2', 'p1',
                    'a4', 'a3', 'a2', 'a1',
                'init'
            ]
        )
