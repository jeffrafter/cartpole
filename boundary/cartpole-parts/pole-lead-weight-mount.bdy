{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:pole-lead-weight-mount",
  "savedAt": "2026-12-12T18:39:23.428Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:4861:client-mvgnmfte",
        "type": "sketch",
        "plane": {
          "kind": "xz"
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -10.5,
              -15.999999999999998
            ],
            "p2": [
              10.5,
              15.999999999999998
            ],
            "id": "element:5250:client-mvgnmfte",
            "loopId": "loop:5251:client-mvgnmfte",
            "edgeIds": [
              "edge:5252:client-mvgnmfte",
              "edge:5253:client-mvgnmfte",
              "edge:5254:client-mvgnmfte",
              "edge:5255:client-mvgnmfte"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:5256:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:5250:client-mvgnmfte",
              "edge": 0
            }
          },
          {
            "id": "constraint:5257:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:5250:client-mvgnmfte",
              "edge": 2
            }
          },
          {
            "id": "constraint:5258:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:5250:client-mvgnmfte",
              "edge": 1
            }
          },
          {
            "id": "constraint:5259:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:5250:client-mvgnmfte",
              "edge": 3
            }
          },
          {
            "id": "constraint:6256:client-mvgnmfte",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:5250:client-mvgnmfte",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:6721:client-mvgnmfte",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:4861:client-mvgnmfte",
        "extent": "dimension",
        "offset": 0,
        "length": 42.1,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:8980:client-mvgnmfte",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:6721:client-mvgnmfte",
            "sketchId": "sketch:4861:client-mvgnmfte",
            "loopId": "loop:5251:client-mvgnmfte",
            "side": "end"
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            -42.1,
            0
          ],
          "normal": [
            0,
            -1,
            0
          ],
          "xAxis": [
            1,
            0,
            0
          ],
          "yAxis": [
            0,
            0,
            1
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -8.5,
              9.999999999999998
            ],
            "p2": [
              8.5,
              13.999999999999998
            ],
            "id": "element:10023:client-mvgnmfte",
            "loopId": "loop:10024:client-mvgnmfte",
            "edgeIds": [
              "edge:10025:client-mvgnmfte",
              "edge:10026:client-mvgnmfte",
              "edge:10027:client-mvgnmfte",
              "edge:10028:client-mvgnmfte"
            ]
          },
          {
            "kind": "point",
            "position": [
              -10.5,
              15.999999999999998
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "vertex",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:6721:client-mvgnmfte",
                    "sketchId": "sketch:4861:client-mvgnmfte",
                    "loopId": "loop:5251:client-mvgnmfte",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6721:client-mvgnmfte",
                    "sketchId": "sketch:4861:client-mvgnmfte",
                    "loopId": "loop:5251:client-mvgnmfte",
                    "edgeId": "edge:5255:client-mvgnmfte",
                    "member": 0
                  }
                },
                "end": "start"
              },
              "world": [
                -10.5,
                -42.1,
                15.999999999999998
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:21675:client-mvgnmfte"
          }
        ],
        "constraints": [
          {
            "id": "constraint:10029:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "edge": 0
            }
          },
          {
            "id": "constraint:10030:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "edge": 2
            }
          },
          {
            "id": "constraint:10031:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "edge": 1
            }
          },
          {
            "id": "constraint:10032:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "edge": 3
            }
          },
          {
            "id": "constraint:22214:client-mvgnmfte",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:21675:client-mvgnmfte",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "vertex": "p4"
            },
            "distance": 2,
            "mode": "horizontal",
            "uiOffset": [
              -105,
              -1
            ]
          },
          {
            "id": "constraint:23017:client-mvgnmfte",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:21675:client-mvgnmfte",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:10023:client-mvgnmfte",
              "vertex": "p4"
            },
            "distance": -2,
            "mode": "vertical",
            "uiOffset": [
              -108,
              -31
            ]
          }
        ],
        "patterns": [
          {
            "id": "pattern:10987:client-mvgnmfte",
            "seedElementIds": [
              "element:10023:client-mvgnmfte"
            ],
            "kind": "linear",
            "copies": 4,
            "step": [
              0,
              -6
            ]
          }
        ]
      },
      {
        "id": "feature:11470:client-mvgnmfte",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:8980:client-mvgnmfte",
        "extent": "dimension",
        "offset": 0,
        "length": 17,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:15157:client-mvgnmfte",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:6721:client-mvgnmfte",
            "sketchId": "sketch:4861:client-mvgnmfte",
            "loopId": "loop:5251:client-mvgnmfte",
            "side": "start"
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            0,
            0
          ],
          "normal": [
            0,
            1,
            0
          ],
          "xAxis": [
            -1,
            0,
            0
          ],
          "yAxis": [
            0,
            0,
            1
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -8.500000000004,
              9.999999999999998
            ],
            "p2": [
              8.499999999996,
              13.999999999999998
            ],
            "id": "element:15574:client-mvgnmfte",
            "loopId": "loop:15575:client-mvgnmfte",
            "edgeIds": [
              "edge:15576:client-mvgnmfte",
              "edge:15577:client-mvgnmfte",
              "edge:15578:client-mvgnmfte",
              "edge:15579:client-mvgnmfte"
            ]
          },
          {
            "kind": "point",
            "position": [
              -10.5,
              15.999999999999998
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "vertex",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:6721:client-mvgnmfte",
                    "sketchId": "sketch:4861:client-mvgnmfte",
                    "loopId": "loop:5251:client-mvgnmfte",
                    "side": "start"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6721:client-mvgnmfte",
                    "sketchId": "sketch:4861:client-mvgnmfte",
                    "loopId": "loop:5251:client-mvgnmfte",
                    "edgeId": "edge:5253:client-mvgnmfte",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                10.5,
                0,
                15.999999999999998
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:17454:client-mvgnmfte"
          }
        ],
        "constraints": [
          {
            "id": "constraint:15580:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "edge": 0
            }
          },
          {
            "id": "constraint:15581:client-mvgnmfte",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "edge": 2
            }
          },
          {
            "id": "constraint:15582:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "edge": 1
            }
          },
          {
            "id": "constraint:15583:client-mvgnmfte",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "edge": 3
            }
          },
          {
            "id": "constraint:17835:client-mvgnmfte",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "vertex": "p4"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:17454:client-mvgnmfte",
              "vertex": "position"
            },
            "distance": -2,
            "mode": "horizontal",
            "uiOffset": [
              -65,
              9
            ]
          },
          {
            "id": "constraint:18574:client-mvgnmfte",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:17454:client-mvgnmfte",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:15574:client-mvgnmfte",
              "vertex": "p4"
            },
            "distance": -2,
            "mode": "vertical",
            "uiOffset": [
              -62,
              -21
            ]
          }
        ],
        "patterns": [
          {
            "id": "pattern:19883:client-mvgnmfte",
            "seedElementIds": [
              "element:15574:client-mvgnmfte"
            ],
            "kind": "linear",
            "copies": 4,
            "step": [
              0,
              -6
            ]
          }
        ]
      },
      {
        "id": "feature:20110:client-mvgnmfte",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:15157:client-mvgnmfte",
        "extent": "dimension",
        "offset": 0,
        "length": 17,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      }
    ],
    "parameters": [],
    "groups": [],
    "assemblyComponents": [],
    "assemblyPlacements": [],
    "assemblyJoints": []
  }
}
