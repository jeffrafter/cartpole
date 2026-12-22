{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:outer-cap",
  "savedAt": "2026-12-12T18:39:18.554Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:24357:client-ms3m5iow",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:35365:client-mqp9c42q",
            "family": "imported_faces",
            "member": 56
          },
          "localOrigin": [
            1.2434497875801753e-14,
            7.105427357601002e-15
          ],
          "origin": [
            -1.2045919817182948e-14,
            -6.700128516795578e-15,
            1000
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
          ],
          "referenceMode": "snapshot"
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -14.99999998227193,
              -24.999999998006885
            ],
            "p2": [
              14.99999998227193,
              25.000000001993083
            ],
            "id": "element:24607:client-ms3m5iow",
            "loopId": "loop:24608:client-ms3m5iow",
            "edgeIds": [
              "edge:24609:client-ms3m5iow",
              "edge:24610:client-ms3m5iow",
              "edge:24611:client-ms3m5iow",
              "edge:24612:client-ms3m5iow"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:24613:client-ms3m5iow",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:24607:client-ms3m5iow",
              "edge": 0
            }
          },
          {
            "id": "constraint:24614:client-ms3m5iow",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:24607:client-ms3m5iow",
              "edge": 2
            }
          },
          {
            "id": "constraint:24615:client-ms3m5iow",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:24607:client-ms3m5iow",
              "edge": 1
            }
          },
          {
            "id": "constraint:24616:client-ms3m5iow",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:24607:client-ms3m5iow",
              "edge": 3
            }
          },
          {
            "id": "constraint:25513:client-ms3m5iow",
            "type": "coincident",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:24607:client-ms3m5iow",
              "vertex": "center"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:26152:client-ms3m5iow",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:24357:client-ms3m5iow",
        "extent": "dimension",
        "offset": 0,
        "length": 87,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": true
      },
      {
        "id": "sketch:27864:client-ms3m5iow",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:26152:client-ms3m5iow",
            "sketchId": "sketch:24357:client-ms3m5iow",
            "loopId": "loop:24608:client-ms3m5iow",
            "side": "end"
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            1.298106921100183e-15,
            980
          ],
          "normal": [
            0,
            0,
            -1
          ],
          "xAxis": [
            1,
            0,
            0
          ],
          "yAxis": [
            0,
            -1,
            0
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -10.5,
              -20.5
            ],
            "p2": [
              10.5,
              20.5
            ],
            "id": "element:28244:client-ms3m5iow",
            "loopId": "loop:28245:client-ms3m5iow",
            "edgeIds": [
              "edge:28246:client-ms3m5iow",
              "edge:28247:client-ms3m5iow",
              "edge:28248:client-ms3m5iow",
              "edge:28249:client-ms3m5iow"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:28250:client-ms3m5iow",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:28244:client-ms3m5iow",
              "edge": 0
            }
          },
          {
            "id": "constraint:28251:client-ms3m5iow",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:28244:client-ms3m5iow",
              "edge": 2
            }
          },
          {
            "id": "constraint:28252:client-ms3m5iow",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:28244:client-ms3m5iow",
              "edge": 1
            }
          },
          {
            "id": "constraint:28253:client-ms3m5iow",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:28244:client-ms3m5iow",
              "edge": 3
            }
          },
          {
            "id": "constraint:28886:client-ms3m5iow",
            "type": "coincident",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:28244:client-ms3m5iow",
              "vertex": "center"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:28927:client-ms3m5iow",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:27864:client-ms3m5iow",
        "extent": "dimension",
        "offset": 0,
        "length": 82,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:11849:client-mtoimu1t",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:26152:client-ms3m5iow",
            "sketchId": "sketch:24357:client-ms3m5iow",
            "loopId": "loop:24608:client-ms3m5iow",
            "edgeId": "edge:24612:client-ms3m5iow",
            "member": 0
          },
          "localOrigin": [
            1.9931007955165114e-9,
            0
          ],
          "origin": [
            -14.99999998227193,
            1.993099019159672e-9,
            956.5
          ],
          "normal": [
            -1,
            0,
            0
          ],
          "xAxis": [
            0,
            -1,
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
            "kind": "circle",
            "center": [
              -10.000000004822768,
              30.499999996755044
            ],
            "radius": 3.3,
            "id": "element:12169:client-mtoimu1t",
            "loopId": "loop:12170:client-mtoimu1t",
            "edgeId": "edge:12171:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              9.999999995177232,
              30.499999996755044
            ],
            "radius": 3.3,
            "id": "element:12502:client-mtoimu1t",
            "loopId": "loop:12503:client-mtoimu1t",
            "edgeId": "edge:12504:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              -10.024335413003278,
              -35.48800862171477
            ],
            "radius": 3.3,
            "id": "element:13459:client-mtoimu1t",
            "loopId": "loop:13460:client-mtoimu1t",
            "edgeId": "edge:13461:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              9.975664586996722,
              -35.48800862171477
            ],
            "radius": 3.3,
            "id": "element:13462:client-mtoimu1t",
            "loopId": "loop:13463:client-mtoimu1t",
            "edgeId": "edge:13464:client-mtoimu1t"
          },
          {
            "kind": "line",
            "points": [
              [
                -4.822767428793657e-9,
                43.499999996755044
              ],
              [
                -4.822767428793657e-9,
                30.499999996755044
              ]
            ],
            "id": "element:15247:client-mtoimu1t",
            "closed": false,
            "segmentIds": [
              "segment:15248:client-mtoimu1t"
            ],
            "construction": true
          },
          {
            "kind": "point",
            "position": [
              -4.822767428793657e-9,
              43.499999996755044
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "side": "start"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "edgeId": "edge:24612:client-ms3m5iow",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                1062,
                14.000000001993097,
                14.999999982272152
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:20726:client-mtoimu1t"
          },
          {
            "kind": "line",
            "points": [
              [
                -0.02433541300327875,
                -43.48800862171477
              ],
              [
                -0.02433541300327875,
                -35.48800862171477
              ]
            ],
            "id": "element:21812:client-mtoimu1t",
            "closed": false,
            "segmentIds": [
              "segment:21813:client-mtoimu1t"
            ],
            "construction": true
          },
          {
            "kind": "point",
            "position": [
              -0.02433541300327875,
              -43.48800862171477
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "edgeId": "edge:24612:client-ms3m5iow",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                975,
                14.000000001993097,
                14.999999982272133
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:24433:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              -9.99999998639488,
              12.499999842682778
            ],
            "radius": 2.8,
            "id": "element:25705:client-mtoimu1t",
            "loopId": "loop:25706:client-mtoimu1t",
            "edgeId": "edge:25707:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              10.000000017415578,
              12.499999842682778
            ],
            "radius": 2.8,
            "id": "element:25926:client-mtoimu1t",
            "loopId": "loop:25927:client-mtoimu1t",
            "edgeId": "edge:25928:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              -9.999999993254455,
              -17.50000015731722
            ],
            "radius": 2.799999043963533,
            "id": "element:26295:client-mtoimu1t",
            "loopId": "loop:26296:client-mtoimu1t",
            "edgeId": "edge:26297:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              10.000000008879654,
              -17.50000015731722
            ],
            "radius": 2.8,
            "id": "element:26298:client-mtoimu1t",
            "loopId": "loop:26299:client-mtoimu1t",
            "edgeId": "edge:26300:client-mtoimu1t"
          },
          {
            "kind": "point",
            "position": [
              -24.999999997166537,
              -43.500000127524885
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "vertex",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_wall",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "edgeId": "edge:24611:client-ms3m5iow",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:26152:client-ms3m5iow",
                    "sketchId": "sketch:24357:client-ms3m5iow",
                    "loopId": "loop:24608:client-ms3m5iow",
                    "edgeId": "edge:24612:client-ms3m5iow",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                975,
                39.00000000199309,
                14.999999982272133
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:29917:client-mtoimu1t"
          }
        ],
        "constraints": [
          {
            "id": "constraint:14141:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:12169:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:12502:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": [
              -114,
              -104
            ]
          },
          {
            "id": "constraint:14548:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:12169:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:12502:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical",
            "uiOffset": [
              318,
              3
            ]
          },
          {
            "id": "constraint:15831:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "vertex": 0
            },
            "b": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "vertex": 1
            },
            "distance": 13,
            "mode": "direct",
            "uiOffset": [
              141,
              -117
            ]
          },
          {
            "id": "constraint:17723:client-mtoimu1t",
            "type": "vertical",
            "seg": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "edge": 0
            },
            "uiOffset": null
          },
          {
            "id": "constraint:18310:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:12169:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "vertex": 1
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:18781:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:12169:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "vertex": 1
            },
            "distance": 10,
            "mode": "horizontal",
            "uiOffset": [
              -2,
              58
            ]
          },
          {
            "id": "constraint:20959:client-mtoimu1t",
            "type": "coincident",
            "a": {
              "elementIndex": 4,
              "elementId": "element:15247:client-mtoimu1t",
              "vertex": 0
            },
            "b": {
              "elementIndex": 5,
              "elementId": "element:20726:client-mtoimu1t",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:22192:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "vertex": 0
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "vertex": 1
            },
            "distance": 8,
            "mode": "direct"
          },
          {
            "id": "constraint:22714:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:13459:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:13462:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": null
          },
          {
            "id": "constraint:22985:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:13459:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:13462:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:23618:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "vertex": 1
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:13462:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical",
            "uiOffset": [
              -66,
              -81
            ]
          },
          {
            "id": "constraint:23735:client-mtoimu1t",
            "type": "vertical",
            "seg": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "edge": 0
            }
          },
          {
            "id": "constraint:24148:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 3,
              "elementId": "element:13462:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "vertex": 1
            },
            "distance": -10,
            "mode": "horizontal"
          },
          {
            "id": "constraint:24674:client-mtoimu1t",
            "type": "coincident",
            "a": {
              "elementIndex": 6,
              "elementId": "element:21812:client-mtoimu1t",
              "vertex": 0
            },
            "b": {
              "elementIndex": 7,
              "elementId": "element:24433:client-mtoimu1t",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:27371:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 8,
              "elementId": "element:25705:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 9,
              "elementId": "element:25926:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": [
              -10,
              43
            ]
          },
          {
            "id": "constraint:27624:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 8,
              "elementId": "element:25705:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 9,
              "elementId": "element:25926:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:27889:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 11,
              "elementId": "element:26298:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": [
              -12,
              -39
            ]
          },
          {
            "id": "constraint:28154:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 11,
              "elementId": "element:26298:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:28361:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 8,
              "elementId": "element:25705:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "horizontal"
          },
          {
            "id": "constraint:28574:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 8,
              "elementId": "element:25705:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": -30,
            "mode": "vertical"
          },
          {
            "id": "constraint:30618:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 12,
              "elementId": "element:29917:client-mtoimu1t",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 26,
            "mode": "vertical"
          },
          {
            "id": "constraint:30719:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 12,
              "elementId": "element:29917:client-mtoimu1t",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 10,
              "elementId": "element:26295:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 15,
            "mode": "horizontal"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:24805:client-mtoimu1t",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:11849:client-mtoimu1t",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:31802:client-mtoimu1t",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:26152:client-ms3m5iow",
            "sketchId": "sketch:24357:client-ms3m5iow",
            "loopId": "loop:24608:client-ms3m5iow",
            "edgeId": "edge:24610:client-ms3m5iow",
            "member": 0
          },
          "localOrigin": [
            -1.9931007955165114e-9,
            0
          ],
          "origin": [
            14.99999998227193,
            1.993099019159672e-9,
            956.5
          ],
          "normal": [
            1,
            0,
            0
          ],
          "xAxis": [
            0,
            1,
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
            "kind": "circle",
            "center": [
              -10.000000018931855,
              34.10242851943209
            ],
            "radius": 2.8,
            "id": "element:32040:client-mtoimu1t",
            "loopId": "loop:32041:client-mtoimu1t",
            "edgeId": "edge:32042:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              9.999999981068147,
              34.10242849581851
            ],
            "radius": 2.8,
            "id": "element:32283:client-mtoimu1t",
            "loopId": "loop:32284:client-mtoimu1t",
            "edgeId": "edge:32285:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              -10.000000018931855,
              9.999999924215583
            ],
            "radius": 2.8,
            "id": "element:32638:client-mtoimu1t",
            "loopId": "loop:32639:client-mtoimu1t",
            "edgeId": "edge:32640:client-mtoimu1t"
          },
          {
            "kind": "circle",
            "center": [
              9.999999981068143,
              9.999999980230116
            ],
            "radius": 2.8,
            "id": "element:32641:client-mtoimu1t",
            "loopId": "loop:32642:client-mtoimu1t",
            "edgeId": "edge:32643:client-mtoimu1t"
          }
        ],
        "constraints": [
          {
            "id": "constraint:33272:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:32040:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:32283:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": [
              20,
              -30
            ]
          },
          {
            "id": "constraint:33565:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:32040:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:32283:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:33908:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:32040:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:32638:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "horizontal",
            "uiOffset": [
              -120,
              0
            ]
          },
          {
            "id": "constraint:34099:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:32638:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:32641:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 20,
            "mode": "horizontal",
            "uiOffset": [
              20,
              -33
            ]
          },
          {
            "id": "constraint:34314:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:32638:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:32641:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:34781:client-mtoimu1t",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:32638:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:32040:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 24.10242863860026,
            "mode": "vertical"
          },
          {
            "id": "constraint:3001:client-mtokfxft",
            "type": "linear_dim",
            "a": {
              "elementIndex": 3,
              "elementId": "element:32641:client-mtoimu1t",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": -9.999999988743605,
            "mode": "horizontal",
            "uiOffset": [
              14,
              74
            ]
          },
          {
            "id": "constraint:4350:client-mtokfxft",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:32641:client-mtoimu1t",
              "vertex": "center"
            },
            "distance": 10,
            "mode": "vertical",
            "uiOffset": [
              104,
              57
            ]
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:6941:client-mtokfxft",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:31802:client-mtoimu1t",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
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
