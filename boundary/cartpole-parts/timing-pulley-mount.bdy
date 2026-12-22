{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:timing-pulley-mount",
  "savedAt": "2026-12-12T18:39:16.878Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:199:client-mr2i8wzb",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:34149:client-mqp9c42q",
            "family": "imported_faces",
            "member": 165
          },
          "localOrigin": [
            3.197442310920451e-14,
            -2.4868995751603507e-14
          ],
          "origin": [
            -3.327893516313907e-14,
            2.490594428791251e-14,
            24.80000000000001
          ],
          "normal": [
            -2.27589245885056e-17,
            8.69174208022208e-18,
            1
          ],
          "xAxis": [
            1,
            0,
            2.27589245885056e-17
          ],
          "yAxis": [
            1.978147025465151e-34,
            1,
            -8.69174208022208e-18
          ],
          "referenceMode": "snapshot"
        },
        "elements": [
          {
            "kind": "point",
            "position": [
              -2.599999904632567,
              -1.380631473132176e-16
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                2.5999999046325684,
                -2.799999237060547,
                5.289412494270504e-15
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:1559:client-mr2i8wzb"
          },
          {
            "kind": "circle",
            "center": [
              -8.499999989776542,
              9.374009479756751e-8
            ],
            "radius": 1.9,
            "id": "element:2291:client-mr2i8wzb",
            "loopId": "loop:2292:client-mr2i8wzb",
            "edgeId": "edge:2293:client-mr2i8wzb"
          },
          {
            "kind": "point",
            "position": [
              4.249999892417766,
              7.361216169219816
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.249999892417766,
                -2.799999237060547,
                -7.36121616921981
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:8297:client-mr2i8wzb"
          },
          {
            "kind": "point",
            "position": [
              4.250000035226493,
              -7.361215687037975
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.250000035226491,
                -2.799999237060547,
                7.361215687037981
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:8705:client-mr2i8wzb"
          },
          {
            "kind": "circle",
            "center": [
              4.249999892417766,
              7.361216169219816
            ],
            "radius": 1.9,
            "id": "element:9954:client-mr2i8wzb",
            "loopId": "loop:9955:client-mr2i8wzb",
            "edgeId": "edge:9956:client-mr2i8wzb"
          },
          {
            "kind": "circle",
            "center": [
              4.250000035226493,
              -7.361215687037975
            ],
            "radius": 1.9,
            "id": "element:11338:client-mr2i8wzb",
            "loopId": "loop:11339:client-mr2i8wzb",
            "edgeId": "edge:11340:client-mr2i8wzb"
          },
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 12,
            "id": "element:13488:client-mr2i8wzb",
            "loopId": "loop:13489:client-mr2i8wzb",
            "edgeId": "edge:13490:client-mr2i8wzb"
          }
        ],
        "constraints": [
          {
            "id": "constraint:10249:client-mr2i8wzb",
            "type": "coincident",
            "a": {
              "elementIndex": 4,
              "elementId": "element:9954:client-mr2i8wzb",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:8297:client-mr2i8wzb",
              "vertex": "position"
            },
            "uiOffset": [
              95,
              -1
            ]
          },
          {
            "id": "constraint:11755:client-mr2i8wzb",
            "type": "coincident",
            "a": {
              "elementIndex": 5,
              "elementId": "element:11338:client-mr2i8wzb",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:8705:client-mr2i8wzb",
              "vertex": "position"
            },
            "uiOffset": [
              75,
              -41
            ]
          },
          {
            "id": "constraint:14421:client-mr2i8wzb",
            "type": "coincident",
            "a": {
              "elementIndex": 6,
              "elementId": "element:13488:client-mr2i8wzb",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "uiOffset": [
              88,
              0
            ]
          }
        ],
        "patterns": [],
        "name": "Mount sketch"
      },
      {
        "id": "feature:14920:client-mr2i8wzb",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:199:client-mr2i8wzb",
        "extent": "dimension",
        "offset": 0,
        "length": 8,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false,
        "name": "Mount"
      },
      {
        "id": "sketch:4505:client-mrdqi8tj",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:14920:client-mr2i8wzb",
            "sketchId": "sketch:199:client-mr2i8wzb",
            "loopId": "loop:13489:client-mr2i8wzb",
            "side": "end"
          },
          "localOrigin": [
            2.6962130306174004e-9,
            -1.901536705872786e-8
          ],
          "origin": [
            2.6962125865281905e-9,
            -1.901536626437528e-8,
            32.80000000000001
          ],
          "normal": [
            -1.7385364302391456e-32,
            2.167248665452126e-32,
            1
          ],
          "xAxis": [
            -1,
            0,
            -1.7385364302391456e-32
          ],
          "yAxis": [
            -3.767840758275692e-64,
            -1,
            2.167248665452126e-32
          ]
        },
        "elements": [
          {
            "kind": "point",
            "position": [
              -4.33662223815918,
              -5.763562679290771
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.336622238159181,
                -10.799999237060547,
                -5.7635626792907635
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:11429:client-mrdqi8tj"
          },
          {
            "kind": "point",
            "position": [
              -4.163377761480847,
              -8.958869933304598
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.163377761840821,
                -10.799999237060547,
                -8.958869934082024
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:11778:client-mrdqi8tj"
          },
          {
            "kind": "point",
            "position": [
              -4.33662223815918,
              8.958868980407713
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.336622238159179,
                -10.799999237060547,
                8.958868980407722
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:12619:client-mrdqi8tj"
          },
          {
            "kind": "point",
            "position": [
              -4.1633777613933,
              5.7635622040131995
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                -4.163377761840819,
                -10.799999237060547,
                5.763562202453621
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:12884:client-mrdqi8tj"
          },
          {
            "kind": "point",
            "position": [
              8.41337776184082,
              1.5976533889770517
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                8.41337776184082,
                -10.799999237060547,
                1.597653388977057
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:13679:client-mrdqi8tj"
          },
          {
            "kind": "point",
            "position": [
              8.586622237986731,
              -1.5976535063576796
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": null,
              "world": [
                8.58662223815918,
                -10.799999237060547,
                -1.5976535081863341
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:13892:client-mrdqi8tj"
          },
          {
            "kind": "line",
            "points": [
              [
                -4.33662223815918,
                8.958868980407713
              ],
              [
                -4.1633777613933,
                5.7635622040131995
              ]
            ],
            "id": "element:23340:client-mrdqi8tj",
            "segmentIds": [
              "segment:23341:client-mrdqi8tj"
            ],
            "construction": true,
            "closed": false
          },
          {
            "kind": "line",
            "points": [
              [
                8.41337776184082,
                1.5976533889770517
              ],
              [
                8.586622237986731,
                -1.5976535063576796
              ]
            ],
            "id": "element:25092:client-mrdqi8tj",
            "segmentIds": [
              "segment:25093:client-mrdqi8tj"
            ],
            "construction": true,
            "closed": false
          },
          {
            "kind": "line",
            "points": [
              [
                -4.33662223815918,
                -5.763562679290771
              ],
              [
                -4.163377761255854,
                -8.95886993281868
              ]
            ],
            "id": "element:28806:client-mrdqi8tj",
            "segmentIds": [
              "segment:28807:client-mrdqi8tj"
            ],
            "construction": true,
            "closed": false
          },
          {
            "kind": "circle",
            "center": [
              -4.249999999776239,
              7.361215592210456
            ],
            "radius": 2.75,
            "id": "element:30360:client-mrdqi8tj",
            "loopId": "loop:30361:client-mrdqi8tj",
            "edgeId": "edge:30362:client-mrdqi8tj"
          },
          {
            "kind": "circle",
            "center": [
              8.499999999913776,
              -5.869031394212243e-8
            ],
            "radius": 2.75,
            "id": "element:31660:client-mrdqi8tj",
            "loopId": "loop:31661:client-mrdqi8tj",
            "edgeId": "edge:31662:client-mrdqi8tj"
          },
          {
            "kind": "circle",
            "center": [
              -4.249999999707517,
              -7.361216306054725
            ],
            "radius": 2.75,
            "id": "element:32044:client-mrdqi8tj",
            "loopId": "loop:32045:client-mrdqi8tj",
            "edgeId": "edge:32046:client-mrdqi8tj"
          }
        ],
        "constraints": [
          {
            "id": "constraint:23920:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 6,
              "elementId": "element:23340:client-mrdqi8tj",
              "vertex": 0
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:12619:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:24307:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 6,
              "elementId": "element:23340:client-mrdqi8tj",
              "vertex": 1
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:12884:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:25576:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 7,
              "elementId": "element:25092:client-mrdqi8tj",
              "vertex": 0
            },
            "b": {
              "elementIndex": 4,
              "elementId": "element:13679:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:25967:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 7,
              "elementId": "element:25092:client-mrdqi8tj",
              "vertex": 1
            },
            "b": {
              "elementIndex": 5,
              "elementId": "element:13892:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:29416:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 8,
              "elementId": "element:28806:client-mrdqi8tj",
              "vertex": 0
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:11429:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:29807:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 8,
              "elementId": "element:28806:client-mrdqi8tj",
              "vertex": 1
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:11778:client-mrdqi8tj",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:32785:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 11,
              "elementId": "element:32044:client-mrdqi8tj",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 8,
              "elementId": "element:28806:client-mrdqi8tj",
              "vertex": "center"
            }
          },
          {
            "id": "constraint:33727:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 10,
              "elementId": "element:31660:client-mrdqi8tj",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 7,
              "elementId": "element:25092:client-mrdqi8tj",
              "vertex": "center"
            }
          },
          {
            "id": "constraint:34369:client-mrdqi8tj",
            "type": "coincident",
            "a": {
              "elementIndex": 9,
              "elementId": "element:30360:client-mrdqi8tj",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:23340:client-mrdqi8tj",
              "vertex": "center"
            }
          }
        ],
        "patterns": [],
        "name": "Countersink Sketch"
      },
      {
        "id": "feature:241:client-mrfk7bbh",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:4505:client-mrdqi8tj",
        "extent": "dimension",
        "offset": 0,
        "length": 3,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false,
        "name": "Countersink"
      },
      {
        "id": "sketch:6654:client-mrbc9ocz",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:14920:client-mr2i8wzb",
            "sketchId": "sketch:199:client-mr2i8wzb",
            "loopId": "loop:13489:client-mr2i8wzb",
            "side": "end"
          },
          "localOrigin": [
            2.6962130306174004e-9,
            -1.901536705872786e-8
          ],
          "origin": [
            2.6962125865281905e-9,
            -1.901536626872117e-8,
            29.800000000000008
          ],
          "normal": [
            -1.7385364302391456e-32,
            2.167248665452126e-32,
            1
          ],
          "xAxis": [
            -1,
            0,
            -1.7385364302391456e-32
          ],
          "yAxis": [
            -3.767840758275692e-64,
            -1,
            2.167248665452126e-32
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 2.5,
            "id": "element:7064:client-mrbc9ocz",
            "loopId": "loop:7065:client-mrbc9ocz",
            "edgeId": "edge:7066:client-mrbc9ocz"
          }
        ],
        "constraints": [
          {
            "id": "constraint:9466:client-mrbc9ocz",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:7064:client-mrbc9ocz",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": [],
        "name": "Bore Sketch"
      },
      {
        "id": "feature:9679:client-mrbc9ocz",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:6654:client-mrbc9ocz",
        "extent": "dimension",
        "offset": 0,
        "length": 5,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false,
        "name": "Bore"
      },
      {
        "id": "sketch:3019:client-mrh5et7m",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:9679:client-mrbc9ocz",
            "sketchId": "sketch:6654:client-mrbc9ocz",
            "loopId": "loop:7065:client-mrbc9ocz",
            "side": "end"
          },
          "localOrigin": [
            2.165169821211066e-9,
            3.26998614852414e-8
          ],
          "origin": [
            -2.165169821211066e-9,
            -3.269986165671159e-8,
            37.80000000000001
          ],
          "normal": [
            0,
            0,
            1
          ],
          "xAxis": [
            1,
            0,
            0
          ],
          "yAxis": [
            0,
            1,
            0
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -0.5000000000042091,
              1.9999999339612489
            ],
            "p2": [
              0.5000000000042207,
              2.9999999339651016
            ],
            "id": "element:3953:client-mrh5et7m",
            "loopId": "loop:3954:client-mrh5et7m",
            "edgeIds": [
              "edge:3955:client-mrh5et7m",
              "edge:3956:client-mrh5et7m",
              "edge:3957:client-mrh5et7m",
              "edge:3958:client-mrh5et7m"
            ]
          },
          {
            "kind": "line",
            "points": [
              [
                4.742392588628127e-15,
                2.4999999507050874
              ],
              [
                2.7554573532633327e-15,
                -2.6308265034212384e-8
              ]
            ],
            "id": "element:5163:client-mrh5et7m",
            "segmentIds": [
              "segment:5164:client-mrh5et7m"
            ],
            "construction": true,
            "closed": false
          },
          {
            "kind": "rectangle",
            "p1": [
              -2.999999999251597,
              -0.5000000000688533
            ],
            "p2": [
              -2.000000000748402,
              0.5000000000688533
            ],
            "id": "element:7620:client-mrh5et7m",
            "loopId": "loop:7621:client-mrh5et7m",
            "edgeIds": [
              "edge:7622:client-mrh5et7m",
              "edge:7623:client-mrh5et7m",
              "edge:7624:client-mrh5et7m",
              "edge:7625:client-mrh5et7m"
            ]
          },
          {
            "kind": "line",
            "points": [
              [
                -2.4999999999999996,
                -1.4239365837946932e-21
              ],
              [
                2.508734080302753e-16,
                -8.611224294594152e-22
              ]
            ],
            "id": "element:9684:client-mrh5et7m",
            "segmentIds": [
              "segment:9685:client-mrh5et7m"
            ],
            "construction": true,
            "closed": false
          }
        ],
        "constraints": [
          {
            "id": "constraint:3959:client-mrh5et7m",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3953:client-mrh5et7m",
              "edge": 0
            }
          },
          {
            "id": "constraint:3960:client-mrh5et7m",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3953:client-mrh5et7m",
              "edge": 2
            }
          },
          {
            "id": "constraint:3961:client-mrh5et7m",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3953:client-mrh5et7m",
              "edge": 1
            }
          },
          {
            "id": "constraint:3962:client-mrh5et7m",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:3953:client-mrh5et7m",
              "edge": 3
            }
          },
          {
            "id": "constraint:5567:client-mrh5et7m",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:3953:client-mrh5et7m",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:5163:client-mrh5et7m",
              "vertex": 0
            }
          },
          {
            "id": "constraint:6022:client-mrh5et7m",
            "type": "coincident",
            "a": {
              "elementIndex": 1,
              "elementId": "element:5163:client-mrh5et7m",
              "vertex": 1
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "uiOffset": [
              92,
              -7
            ]
          },
          {
            "id": "constraint:6245:client-mrh5et7m",
            "type": "vertical",
            "seg": {
              "elementIndex": 1,
              "elementId": "element:5163:client-mrh5et7m",
              "edge": 0
            }
          },
          {
            "id": "constraint:7626:client-mrh5et7m",
            "type": "horizontal",
            "seg": {
              "elementIndex": 2,
              "elementId": "element:7620:client-mrh5et7m",
              "edge": 0
            }
          },
          {
            "id": "constraint:7627:client-mrh5et7m",
            "type": "horizontal",
            "seg": {
              "elementIndex": 2,
              "elementId": "element:7620:client-mrh5et7m",
              "edge": 2
            }
          },
          {
            "id": "constraint:7628:client-mrh5et7m",
            "type": "vertical",
            "seg": {
              "elementIndex": 2,
              "elementId": "element:7620:client-mrh5et7m",
              "edge": 1
            }
          },
          {
            "id": "constraint:7629:client-mrh5et7m",
            "type": "vertical",
            "seg": {
              "elementIndex": 2,
              "elementId": "element:7620:client-mrh5et7m",
              "edge": 3
            }
          },
          {
            "id": "constraint:10140:client-mrh5et7m",
            "type": "coincident",
            "a": {
              "elementIndex": 3,
              "elementId": "element:9684:client-mrh5et7m",
              "vertex": 1
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          },
          {
            "id": "constraint:10653:client-mrh5et7m",
            "type": "coincident",
            "a": {
              "elementIndex": 3,
              "elementId": "element:9684:client-mrh5et7m",
              "vertex": 0
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:7620:client-mrh5et7m",
              "vertex": "center"
            }
          },
          {
            "id": "constraint:10808:client-mrh5et7m",
            "type": "horizontal",
            "seg": {
              "elementIndex": 3,
              "elementId": "element:9684:client-mrh5et7m",
              "edge": 0
            }
          },
          {
            "id": "constraint:11295:client-mrh5et7m",
            "type": "linear_dim",
            "a": {
              "elementIndex": 3,
              "elementId": "element:9684:client-mrh5et7m",
              "vertex": 0
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:9684:client-mrh5et7m",
              "vertex": 1
            },
            "distance": 2.5,
            "mode": "direct"
          },
          {
            "id": "constraint:11804:client-mrh5et7m",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:5163:client-mrh5et7m",
              "vertex": 0
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:5163:client-mrh5et7m",
              "vertex": 1
            },
            "distance": 2.5,
            "mode": "direct"
          }
        ],
        "patterns": [],
        "name": "Bore Notches Sketch"
      },
      {
        "id": "feature:12253:client-mrh5et7m",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:3019:client-mrh5et7m",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false,
        "name": "Bore Notch"
      }
    ],
    "parameters": [],
    "groups": [],
    "assemblyComponents": [],
    "assemblyPlacements": [],
    "assemblyJoints": []
  }
}
