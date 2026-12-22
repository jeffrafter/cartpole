{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:cart-base-v5",
  "savedAt": "2026-12-12T18:39:19.160Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:24325:client-mrupxi8t",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:35905:client-mqp9c42q",
            "family": "imported_faces",
            "member": 21
          },
          "localOrigin": [
            3.552713678800501e-15,
            -0.5379817288270807
          ],
          "origin": [
            3.604482846637051e-15,
            6,
            0.5379817288270805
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
          ],
          "referenceMode": "snapshot"
        },
        "elements": [
          {
            "kind": "point",
            "position": [
              5.176916783655035e-17,
              -25.000000003790475
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 19
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  }
                },
                "t": 0.5
              },
              "world": [
                140,
                -6.5,
                -24.999999999999996
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:30894:client-mrupxi8t"
          },
          {
            "kind": "rectangle",
            "p1": [
              -25,
              -25.000000003790475
            ],
            "p2": [
              25,
              44.999999996209525
            ],
            "id": "element:16310:client-mtokfxft",
            "loopId": "loop:16311:client-mtokfxft",
            "edgeIds": [
              "edge:16312:client-mtokfxft",
              "edge:16313:client-mtokfxft",
              "edge:16314:client-mtokfxft",
              "edge:16315:client-mtokfxft"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:16316:client-mtokfxft",
            "type": "horizontal",
            "seg": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "edge": 0
            }
          },
          {
            "id": "constraint:16317:client-mtokfxft",
            "type": "horizontal",
            "seg": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "edge": 2
            }
          },
          {
            "id": "constraint:16318:client-mtokfxft",
            "type": "vertical",
            "seg": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "edge": 1
            }
          },
          {
            "id": "constraint:16319:client-mtokfxft",
            "type": "vertical",
            "seg": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "edge": 3
            }
          },
          {
            "id": "constraint:17120:client-mtokfxft",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:30894:client-mrupxi8t",
              "vertex": "position"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:17847:client-mtokfxft",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:16310:client-mtokfxft",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": 0,
            "mode": "horizontal",
            "uiOffset": null
          }
        ],
        "patterns": [],
        "name": "Cart Base Sketch"
      },
      {
        "id": "feature:30647:client-mtokfxft",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:24325:client-mrupxi8t",
        "extent": "dimension",
        "offset": 0,
        "length": 9,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:42750:client-mtokfxft",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:30647:client-mtokfxft",
            "sketchId": "sketch:24325:client-mrupxi8t",
            "loopId": "loop:16311:client-mtokfxft",
            "edgeId": "edge:16314:client-mtokfxft",
            "member": 0
          },
          "localOrigin": [
            0,
            0
          ],
          "origin": [
            0,
            10.5,
            44.999999996209525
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
            "radius": 2.8,
            "id": "element:42928:client-mtokfxft",
            "loopId": "loop:42929:client-mtokfxft",
            "edgeId": "edge:42930:client-mtokfxft"
          }
        ],
        "constraints": [
          {
            "id": "constraint:43305:client-mtokfxft",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:42928:client-mtokfxft",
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
        "id": "feature:43342:client-mtokfxft",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:42750:client-mtokfxft",
        "extent": "dimension",
        "offset": 0,
        "length": 6,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:4893:client-mtow1xrr",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:30647:client-mtokfxft",
            "sketchId": "sketch:24325:client-mrupxi8t",
            "loopId": "loop:16311:client-mtokfxft",
            "side": "end"
          },
          "localOrigin": [
            0,
            3.790475489040546e-9
          ],
          "origin": [
            5.176916783655035e-17,
            15,
            9.999999996209525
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
            "kind": "point",
            "position": [
              -14.999999254166681,
              5.950000224197325
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35904:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 4
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35904:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 7
                  }
                }
              },
              "world": [
                125.00000074583332,
                -6.499999999999998,
                15.950000224197325
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:5141:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              14.999999263859223,
              5.95000067870669
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 18
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 9
                  }
                }
              },
              "world": [
                154.99999926385922,
                -6.500000000000002,
                15.95000067870669
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:5654:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              15.000002860980715,
              -25.160013557991753
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35901:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 16
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35901:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 7
                  }
                }
              },
              "world": [
                155.00000286098071,
                8.300000190734862,
                -15.160013557991753
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:5977:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              -14.999999572933135,
              -25.1600003992039
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35909:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35909:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 2
                  }
                }
              },
              "world": [
                125.00000042706687,
                3.6999998092651385,
                -15.160000399203899
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:6292:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              8.803634444183634e-7,
              -3.201607619018887e-7
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 17
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  }
                }
              },
              "world": [
                140.00000088036344,
                -12.5,
                9.999999679839238
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:6749:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              -10.000000299495184,
              -9.999999809567763
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 22
                  }
                }
              },
              "world": [
                129.99999970050482,
                -12.5,
                1.9043223709047652e-7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:7016:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              -1.792631105043183e-8,
              -10.000000074514604
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 16
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  }
                }
              },
              "world": [
                139.9999999820737,
                -12.5,
                -7.451460426466383e-8
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:7233:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              9.999999700504816,
              -9.999999809567763
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 14
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  }
                }
              },
              "world": [
                149.99999970050482,
                -12.5,
                1.9043223709047652e-7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:7516:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              3.6981921885573757e-7,
              -20.000000360341446
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 15
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:35905:client-mqp9c42q",
                    "family": "imported_faces",
                    "member": 21
                  }
                }
              },
              "world": [
                140.00000036981922,
                -12.5,
                -10.000000360341444
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:7783:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -14.999999254166681,
              5.950000224197325
            ],
            "radius": 2.8,
            "id": "element:8040:client-mtow1xrr",
            "loopId": "loop:8041:client-mtow1xrr",
            "edgeId": "edge:8042:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -14.999999572933135,
              -25.1600003992039
            ],
            "radius": 2.8,
            "id": "element:8587:client-mtow1xrr",
            "loopId": "loop:8588:client-mtow1xrr",
            "edgeId": "edge:8589:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              15.000002860980715,
              -25.160013557991753
            ],
            "radius": 2.8,
            "id": "element:9142:client-mtow1xrr",
            "loopId": "loop:9143:client-mtow1xrr",
            "edgeId": "edge:9144:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -10.000000299495184,
              -9.999999809567763
            ],
            "radius": 2.8,
            "id": "element:9563:client-mtow1xrr",
            "loopId": "loop:9564:client-mtow1xrr",
            "edgeId": "edge:9565:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              3.698192188039684e-7,
              -20.000000360341446
            ],
            "radius": 2.8,
            "id": "element:9960:client-mtow1xrr",
            "loopId": "loop:9961:client-mtow1xrr",
            "edgeId": "edge:9962:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -1.7926311102200998e-8,
              -10.000000074514604
            ],
            "radius": 2.8,
            "id": "element:10357:client-mtow1xrr",
            "loopId": "loop:10358:client-mtow1xrr",
            "edgeId": "edge:10359:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 2.8,
            "id": "element:11070:client-mtow1xrr",
            "loopId": "loop:11071:client-mtow1xrr",
            "edgeId": "edge:11072:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              9.999999700504816,
              -9.999999809567763
            ],
            "radius": 2.8,
            "id": "element:11485:client-mtow1xrr",
            "loopId": "loop:11486:client-mtow1xrr",
            "edgeId": "edge:11487:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              14.999999263859223,
              5.95000067870669
            ],
            "radius": 2.8,
            "id": "element:11860:client-mtow1xrr",
            "loopId": "loop:11861:client-mtow1xrr",
            "edgeId": "edge:11862:client-mtow1xrr"
          }
        ],
        "constraints": [
          {
            "id": "constraint:12642:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 9,
              "elementId": "element:8040:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:5141:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:12981:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 10,
              "elementId": "element:8587:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:6292:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:13286:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 12,
              "elementId": "element:9563:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 5,
              "elementId": "element:7016:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:13633:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 14,
              "elementId": "element:10357:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:7233:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:13986:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 15,
              "elementId": "element:11070:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          },
          {
            "id": "constraint:14797:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 17,
              "elementId": "element:11860:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:5654:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:15178:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 16,
              "elementId": "element:11485:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 7,
              "elementId": "element:7516:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:15617:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 13,
              "elementId": "element:9960:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 8,
              "elementId": "element:7783:client-mtow1xrr",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:16058:client-mtow1xrr",
            "type": "coincident",
            "a": {
              "elementIndex": 11,
              "elementId": "element:9142:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:5977:client-mtow1xrr",
              "vertex": "position"
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:16165:client-mtow1xrr",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:4893:client-mtow1xrr",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "feature:17493:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16312:client-mtokfxft",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16313:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:18057:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16312:client-mtokfxft",
              "member": 1
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16315:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:19069:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16313:client-mtokfxft",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16314:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:19757:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16314:client-mtokfxft",
              "member": 1
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:30647:client-mtokfxft",
              "sketchId": "sketch:24325:client-mrupxi8t",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16315:client-mtokfxft",
              "member": 1
            }
          }
        ]
      }
    ],
    "parameters": [],
    "groups": [],
    "assemblyComponents": [],
    "assemblyPlacements": [],
    "assemblyJoints": []
  }
}
