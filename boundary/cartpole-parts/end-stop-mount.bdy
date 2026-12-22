{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:end-stop-mount",
  "savedAt": "2026-12-12T18:39:21.722Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:68909:client-mvjk98sm",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -15.000000000001986,
              -25.000000000000057
            ],
            "p2": [
              14.999999999997987,
              25.000000000000057
            ],
            "id": "element:69242:client-mvjk98sm",
            "loopId": "loop:69243:client-mvjk98sm",
            "edgeIds": [
              "edge:69244:client-mvjk98sm",
              "edge:69245:client-mvjk98sm",
              "edge:69246:client-mvjk98sm",
              "edge:69247:client-mvjk98sm"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:69248:client-mvjk98sm",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69242:client-mvjk98sm",
              "edge": 0
            }
          },
          {
            "id": "constraint:69249:client-mvjk98sm",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69242:client-mvjk98sm",
              "edge": 2
            }
          },
          {
            "id": "constraint:69250:client-mvjk98sm",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69242:client-mvjk98sm",
              "edge": 1
            }
          },
          {
            "id": "constraint:69251:client-mvjk98sm",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69242:client-mvjk98sm",
              "edge": 3
            }
          },
          {
            "id": "constraint:69754:client-mvjk98sm",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:69242:client-mvjk98sm",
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
        "id": "feature:6236:client-mvkcv15u",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:68909:client-mvjk98sm",
        "extent": "dimension",
        "offset": 0,
        "length": 30,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:7571:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:6236:client-mvkcv15u",
            "sketchId": "sketch:68909:client-mvjk98sm",
            "loopId": "loop:69243:client-mvjk98sm",
            "edgeId": "edge:69247:client-mvjk98sm",
            "member": 0
          },
          "localOrigin": [
            2.737721160883666e-11,
            0
          ],
          "origin": [
            -16,
            2.737898796567606e-11,
            12.5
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
            "kind": "rectangle",
            "p1": [
              -20.500000000005024,
              -10.5
            ],
            "p2": [
              20.499999999995026,
              10.5
            ],
            "id": "element:7816:client-mvkcv15u",
            "loopId": "loop:7817:client-mvkcv15u",
            "edgeIds": [
              "edge:7818:client-mvkcv15u",
              "edge:7819:client-mvkcv15u",
              "edge:7820:client-mvkcv15u",
              "edge:7821:client-mvkcv15u"
            ]
          },
          {
            "kind": "point",
            "position": [
              -25.000000000027434,
              17.5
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
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69246:client-mvjk98sm",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69247:client-mvjk98sm",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                -15.000000000001986,
                25.000000000000057,
                30
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:40371:client-mvkcv15u"
          },
          {
            "kind": "point",
            "position": [
              -25.000000000027434,
              -12.5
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
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69246:client-mvjk98sm",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69247:client-mvjk98sm",
                    "member": 0
                  }
                },
                "end": "start"
              },
              "world": [
                -15.000000000001986,
                25.000000000000057,
                0
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:40612:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:7822:client-mvkcv15u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7816:client-mvkcv15u",
              "edge": 0
            }
          },
          {
            "id": "constraint:7823:client-mvkcv15u",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7816:client-mvkcv15u",
              "edge": 2
            }
          },
          {
            "id": "constraint:7824:client-mvkcv15u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7816:client-mvkcv15u",
              "edge": 1
            }
          },
          {
            "id": "constraint:7825:client-mvkcv15u",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:7816:client-mvkcv15u",
              "edge": 3
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:8533:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:7571:client-mvkcv15u",
        "extent": "through_all",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:9240:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:6236:client-mvkcv15u",
            "sketchId": "sketch:68909:client-mvjk98sm",
            "loopId": "loop:69243:client-mvjk98sm",
            "side": "end"
          },
          "localOrigin": [
            0,
            -2.737721160883666e-11
          ],
          "origin": [
            0,
            2.737898796567606e-11,
            25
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
            "kind": "circle",
            "center": [
              7.999999999996039,
              10
            ],
            "radius": 3.3,
            "id": "element:9637:client-mvkcv15u",
            "loopId": "loop:9638:client-mvkcv15u",
            "edgeId": "edge:9639:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:10770:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:9637:client-mvkcv15u",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": -8,
            "mode": "horizontal"
          },
          {
            "id": "constraint:11703:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:9637:client-mvkcv15u",
              "vertex": "center"
            },
            "distance": 10,
            "mode": "vertical"
          }
        ],
        "patterns": [
          {
            "id": "pattern:12230:client-mvkcv15u",
            "seedElementIds": [
              "element:9637:client-mvkcv15u"
            ],
            "kind": "linear",
            "copies": 1,
            "step": [
              0,
              -20
            ]
          }
        ]
      },
      {
        "id": "feature:12545:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:9240:client-mvkcv15u",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:13078:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:6236:client-mvkcv15u",
            "sketchId": "sketch:68909:client-mvjk98sm",
            "loopId": "loop:69243:client-mvjk98sm",
            "side": "end"
          },
          "localOrigin": [
            0,
            -2.737721160883666e-11
          ],
          "origin": [
            0,
            2.737898796567606e-11,
            25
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
            "kind": "circle",
            "center": [
              -6.000000000002985,
              -18.00000000000006
            ],
            "radius": 3,
            "id": "element:13363:client-mvkcv15u",
            "loopId": "loop:13364:client-mvkcv15u",
            "edgeId": "edge:13365:client-mvkcv15u"
          },
          {
            "kind": "point",
            "position": [
              -15.000000000001986,
              -25.00000000000006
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
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69244:client-mvjk98sm",
                    "member": 0
                  }
                },
                "end": "start"
              },
              "world": [
                -15.000000000001986,
                -25.000000000000057,
                30
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:16176:client-mvkcv15u"
          },
          {
            "kind": "circle",
            "center": [
              -6.000000000002986,
              18.000000000000057
            ],
            "radius": 3,
            "id": "element:21115:client-mvkcv15u",
            "loopId": "loop:21116:client-mvkcv15u",
            "edgeId": "edge:21117:client-mvkcv15u"
          },
          {
            "kind": "point",
            "position": [
              -15.000000000001986,
              25.000000000000057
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
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6236:client-mvkcv15u",
                    "sketchId": "sketch:68909:client-mvjk98sm",
                    "loopId": "loop:69243:client-mvjk98sm",
                    "edgeId": "edge:69247:client-mvjk98sm",
                    "member": 0
                  }
                },
                "end": "start"
              },
              "world": [
                -15.000000000001986,
                25.000000000000057,
                30
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:21698:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:16647:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:13363:client-mvkcv15u",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:16176:client-mvkcv15u",
              "vertex": "position"
            },
            "distance": -9,
            "mode": "horizontal"
          },
          {
            "id": "constraint:17662:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:13363:client-mvkcv15u",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:16176:client-mvkcv15u",
              "vertex": "position"
            },
            "distance": -7,
            "mode": "vertical"
          },
          {
            "id": "constraint:22395:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": 3,
              "elementId": "element:21698:client-mvkcv15u",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:21115:client-mvkcv15u",
              "vertex": "center"
            },
            "distance": 9,
            "mode": "horizontal",
            "uiOffset": null
          },
          {
            "id": "constraint:23088:client-mvkcv15u",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:21115:client-mvkcv15u",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:21698:client-mvkcv15u",
              "vertex": "position"
            },
            "distance": 7,
            "mode": "vertical",
            "uiOffset": null
          }
        ],
        "patterns": [
          {
            "id": "pattern:18807:client-mvkcv15u",
            "seedElementIds": [
              "element:13363:client-mvkcv15u"
            ],
            "kind": "linear",
            "copies": 1,
            "step": [
              0,
              9
            ]
          },
          {
            "id": "pattern:23631:client-mvkcv15u",
            "seedElementIds": [
              "element:21115:client-mvkcv15u"
            ],
            "kind": "linear",
            "copies": 1,
            "step": [
              0,
              -9
            ]
          }
        ]
      },
      {
        "id": "feature:23970:client-mvkcv15u",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:13078:client-mvkcv15u",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:25013:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:23970:client-mvkcv15u",
            "sketchId": "sketch:13078:client-mvkcv15u",
            "loopId": "loop:13364:client-mvkcv15u",
            "side": "end"
          },
          "localOrigin": [
            -8.881784197001252e-16,
            -2.7320368189975852e-11
          ],
          "origin": [
            -6.999999999999999,
            -17.99999999997268,
            29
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
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 1.25,
            "id": "element:25276:client-mvkcv15u",
            "loopId": "loop:25277:client-mvkcv15u",
            "edgeId": "edge:25278:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:25943:client-mvkcv15u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:25276:client-mvkcv15u",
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
        "id": "feature:26132:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:25013:client-mvkcv15u",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:26515:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:23970:client-mvkcv15u",
            "sketchId": "sketch:13078:client-mvkcv15u",
            "loopId": "loop:13364:client-mvkcv15u#pattern:18807:client-mvkcv15u:1",
            "side": "end"
          },
          "localOrigin": [
            -8.881784197001252e-16,
            2.3839125695701568e-7
          ],
          "origin": [
            -6.999999999999999,
            -8.999999999972678,
            29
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
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 1.25,
            "id": "element:26856:client-mvkcv15u",
            "loopId": "loop:26857:client-mvkcv15u",
            "edgeId": "edge:26858:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:27449:client-mvkcv15u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:26856:client-mvkcv15u",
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
        "id": "feature:27582:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:26515:client-mvkcv15u",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:28895:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:23970:client-mvkcv15u",
            "sketchId": "sketch:13078:client-mvkcv15u",
            "loopId": "loop:21116:client-mvkcv15u#pattern:23631:client-mvkcv15u:1",
            "side": "end"
          },
          "localOrigin": [
            0,
            -2.384494859342112e-7
          ],
          "origin": [
            -7,
            7.000000000030907,
            29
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
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 1.25,
            "id": "element:29100:client-mvkcv15u",
            "loopId": "loop:29101:client-mvkcv15u",
            "edgeId": "edge:29102:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:29895:client-mvkcv15u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:29100:client-mvkcv15u",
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
        "id": "feature:30088:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:28895:client-mvkcv15u",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:30449:client-mvkcv15u",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:23970:client-mvkcv15u",
            "sketchId": "sketch:13078:client-mvkcv15u",
            "loopId": "loop:21116:client-mvkcv15u",
            "side": "end"
          },
          "localOrigin": [
            0,
            -3.090860900556436e-11
          ],
          "origin": [
            -7,
            16.00000000003091,
            29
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
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 1.25,
            "id": "element:30636:client-mvkcv15u",
            "loopId": "loop:30637:client-mvkcv15u",
            "edgeId": "edge:30638:client-mvkcv15u"
          }
        ],
        "constraints": [
          {
            "id": "constraint:31259:client-mvkcv15u",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:30636:client-mvkcv15u",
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
        "id": "feature:31410:client-mvkcv15u",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:30449:client-mvkcv15u",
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
