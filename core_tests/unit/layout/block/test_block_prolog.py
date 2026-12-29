"""
Created on 19 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/layout/block/test_block_prolog.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

from mrcs_core.layout.block.block import Block
from mrcs_core.layout.segment.prolog_link_set import LinkSet
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestBlockProlog(MRCSTestCase):
    __block_jdict = None


    @classmethod
    def setUpClass(cls):
        cls.__block_jdict = cls.load_json('turnout_block.json')


    def test_as_prolog_segments_str(self):
        block = Block.construct_from_jdict(self.__block_jdict)
        prolog = block.as_prolog_segments()
        self.assertEqual(2, len(prolog))
        self.assertEqual('PrologTurnoutSegment:{location:SegmentLocation:{block_label:BN06, segment_label:TW01}, '
                         'p0_length:195, p1_length:186}', str(prolog[0]))
        self.assertEqual('PrologTurnoutSegment:{location:SegmentLocation:{block_label:BN06, segment_label:TW02}, '
                         'p0_length:195, p1_length:186}', str(prolog[1]))


    def test_as_prolog_segments_repr(self):
        block = Block.construct_from_jdict(self.__block_jdict)
        prolog = block.as_prolog_segments()
        self.assertEqual(2, len(prolog))
        self.assertEqual('turnout(bn06-tw01, 195, 186).', repr(prolog[0]))
        self.assertEqual('turnout(bn06-tw02, 195, 186).', repr(prolog[1]))


    def test_as_prolog_links_str(self):
        block = Block.construct_from_jdict(self.__block_jdict)
        link_set = LinkSet.new()

        block.as_prolog_links(link_set)
        self.assertEqual(8, len(link_set))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW01}, '
                         'next_location:SegmentLocation:{block_label:BS06, segment_label:TW01}, heading:UP{1}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW01}, position:P0{1}}]}', str(link_set.links[0]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BS06, segment_label:TW01}, '
                         'next_location:SegmentLocation:{block_label:BN06, segment_label:TW01}, heading:DOWN{2}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW01}, position:P0{1}}]}', str(link_set.links[1]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW01}, '
                         'next_location:SegmentLocation:{block_label:BN06, segment_label:TW02}, heading:UP{1}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW01}, position:P1{2}}, PrologLinkConstraint:{location:'
                         'SegmentLocation:{block_label:BN06, segment_label:TW02}, position:P1{2}}]}',
                         str(link_set.links[2]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW02}, '
                         'next_location:SegmentLocation:{block_label:BN06, segment_label:TW01}, heading:DOWN{2}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW01}, position:P1{2}}, PrologLinkConstraint:{location:'
                         'SegmentLocation:{block_label:BN06, segment_label:TW02}, position:P1{2}}]}',
                         str(link_set.links[3]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW01}, '
                         'next_location:SegmentLocation:{block_label:BN05, segment_label:SG01}, heading:DOWN{2}, '
                         'constraints:[]}', str(link_set.links[4]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW02}, '
                         'next_location:SegmentLocation:{block_label:BN07, segment_label:SG01}, heading:UP{1}, '
                         'constraints:[]}', str(link_set.links[5]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BN06, segment_label:TW02}, '
                         'next_location:SegmentLocation:{block_label:BS07, segment_label:TW03}, heading:DOWN{2}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW02}, position:P0{1}}]}', str(link_set.links[6]))
        self.assertEqual('PrologLink:{location:SegmentLocation:{block_label:BS07, segment_label:TW03}, '
                         'next_location:SegmentLocation:{block_label:BN06, segment_label:TW02}, heading:UP{1}, '
                         'constraints:[PrologLinkConstraint:{location:SegmentLocation:{block_label:BN06, '
                         'segment_label:TW02}, position:P0{1}}]}', str(link_set.links[7]))


    def test_as_prolog_links_repr(self):
        block = Block.construct_from_jdict(self.__block_jdict)
        link_set = LinkSet.new()

        block.as_prolog_links(link_set)
        self.assertEqual(8, len(link_set))
        self.assertEqual('link(bn06-tw01, bs06-tw01, up, ConfsIn, ConfsOut) :- '
                         'add_conf(tw01-p0, ConfsIn, ConfsOut).', repr(link_set.links[0]))
        self.assertEqual('link(bs06-tw01, bn06-tw01, down, ConfsIn, ConfsOut) :- '
                         'add_conf(tw01-p0, ConfsIn, ConfsOut).', repr(link_set.links[1]))
        self.assertEqual('link(bn06-tw01, bn06-tw02, up, ConfsIn, ConfsOut) :- '
                         'add_conf(tw02-p1, ConfsIn, ConfsMid), add_conf(tw01-p1, ConfsMid, ConfsOut).',
                         repr(link_set.links[2]))
        self.assertEqual('link(bn06-tw02, bn06-tw01, down, ConfsIn, ConfsOut) :- '
                         'add_conf(tw02-p1, ConfsIn, ConfsMid), add_conf(tw01-p1, ConfsMid, ConfsOut).',
                         repr(link_set.links[3]))
        self.assertEqual('link(bn06-tw01, bn05-sg01, down, Confs, Confs).', repr(link_set.links[4]))
        self.assertEqual('link(bn06-tw02, bn07-sg01, up, Confs, Confs).', repr(link_set.links[5]))
        self.assertEqual('link(bn06-tw02, bs07-tw03, down, ConfsIn, ConfsOut) :- '
                         'add_conf(tw02-p0, ConfsIn, ConfsOut).', repr(link_set.links[6]))
        self.assertEqual('link(bs07-tw03, bn06-tw02, up, ConfsIn, ConfsOut) :- '
                         'add_conf(tw02-p0, ConfsIn, ConfsOut).', repr(link_set.links[7]))
