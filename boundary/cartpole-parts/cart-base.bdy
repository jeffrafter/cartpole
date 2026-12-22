{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:cart-base",
  "savedAt": "2026-12-12T18:39:19.755Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "feature:389:client-mttd1u4g",
        "type": "datum_plane",
        "name": "XZ — Cart Base Sketch",
        "source": {
          "kind": "offset",
          "base": {
            "kind": "xz"
          },
          "distance": 0,
          "offsetX": 5.176916783655035e-17,
          "offsetY": -2.220446049250313e-16,
          "offsetZ": 0,
          "rotationXDeg": -180,
          "rotationYDeg": 0,
          "rotationZDeg": -180
        }
      },
      {
        "id": "sketch:22761:client-mtow1xrr",
        "type": "sketch",
        "plane": {
          "kind": "datum",
          "featureId": "feature:389:client-mttd1u4g",
          "origin": [
            5.176916783655035e-17,
            0,
            -2.220446049250313e-16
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
        "id": "extrude:22762:client-mtow1xrr",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:22761:client-mtow1xrr",
        "extent": "dimension",
        "offset": 0,
        "length": 9,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:22763:client-mtow1xrr",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "extrude:22762:client-mtow1xrr",
            "sketchId": "sketch:22761:client-mtow1xrr",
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
            4.5,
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
        "id": "extrude:22764:client-mtow1xrr",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:22763:client-mtow1xrr",
        "extent": "dimension",
        "offset": 0,
        "length": 6,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:22765:client-mtow1xrr",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "extrude:22762:client-mtow1xrr",
            "sketchId": "sketch:22761:client-mtow1xrr",
            "loopId": "loop:16311:client-mtokfxft",
            "side": "end"
          },
          "localOrigin": [
            0,
            3.790475489040546e-9
          ],
          "origin": [
            5.176916783655035e-17,
            9,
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
            },
            "uiOffset": [
              -61,
              24
            ]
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
            },
            "uiOffset": [
              -73,
              0
            ]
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
            },
            "uiOffset": [
              -112,
              -76
            ]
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
            },
            "uiOffset": [
              -28,
              -28
            ]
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
            },
            "uiOffset": [
              80,
              -56
            ]
          }
        ],
        "patterns": []
      },
      {
        "id": "extrude:22766:client-mtow1xrr",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:22765:client-mtow1xrr",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "fillet:22767:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16312:client-mtokfxft",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16313:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "fillet:22768:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16312:client-mtokfxft",
              "member": 1
            },
            "b": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16315:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "fillet:22769:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16313:client-mtokfxft",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16314:client-mtokfxft",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "fillet:22770:client-mtow1xrr",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16314:client-mtokfxft",
              "member": 1
            },
            "b": {
              "type": "feature_wall",
              "featureId": "extrude:22762:client-mtow1xrr",
              "sketchId": "sketch:22761:client-mtow1xrr",
              "loopId": "loop:16311:client-mtokfxft",
              "edgeId": "edge:16315:client-mtokfxft",
              "member": 1
            }
          }
        ]
      },
      {
        "id": "sketch:24832:client-mtow1xrr",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "fillet:22770:client-mtow1xrr",
            "family": "fillet_faces",
            "member": 0
          },
          "localOrigin": [
            -2.3137580740240082e-8,
            -0.6706210319893273
          ],
          "origin": [
            2.3137581589679186e-8,
            0,
            10.670621031989326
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
            "kind": "point",
            "position": [
              -9.99999969628541,
              -9.999999813786955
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
                    "featureId": "fillet:22767:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 4
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "fillet:22770:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                }
              },
              "world": [
                -9.999999700504816,
                6,
                1.9043223753456573e-7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:25775:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              1.7926310578546033e-8,
              -10.000000074514602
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
                    "featureId": "fillet:22767:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 7
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "fillet:22770:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                }
              },
              "world": [
                1.7926311427985136e-8,
                6,
                -7.451460382057462e-8
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:26090:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              9.999496718471976,
              -10.000503377923936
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
                    "featureId": "fillet:22767:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 9
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "fillet:22770:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                }
              },
              "world": [
                10.000000299495184,
                6,
                1.904322366463873e-7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:26437:client-mtow1xrr"
          },
          {
            "kind": "point",
            "position": [
              0.0005032069949403072,
              -19.999748387555428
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
                    "featureId": "fillet:22767:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 6
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "fillet:22770:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                }
              },
              "world": [
                -3.6981921902621417e-7,
                6,
                -10.000000360341446
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:26676:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -7.49999998207369,
              -2.500000074574603
            ],
            "radius": 3,
            "id": "element:30319:client-mtow1xrr",
            "loopId": "loop:30320:client-mtow1xrr",
            "edgeId": "edge:30321:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              7.500000017926309,
              -2.500000074589603
            ],
            "radius": 3,
            "id": "element:30616:client-mtow1xrr",
            "loopId": "loop:30617:client-mtow1xrr",
            "edgeId": "edge:30618:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              -7.49999998207369,
              -17.500000074604603
            ],
            "radius": 3,
            "id": "element:31019:client-mtow1xrr",
            "loopId": "loop:31020:client-mtow1xrr",
            "edgeId": "edge:31021:client-mtow1xrr"
          },
          {
            "kind": "circle",
            "center": [
              7.500000017926311,
              -17.500000074619603
            ],
            "radius": 3,
            "id": "element:31292:client-mtow1xrr",
            "loopId": "loop:31293:client-mtow1xrr",
            "edgeId": "edge:31294:client-mtow1xrr"
          }
        ],
        "constraints": [
          {
            "id": "constraint:33344:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 5,
              "elementId": "element:30616:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": 15,
            "mode": "horizontal",
            "locked": true,
            "uiOffset": [
              71,
              35
            ]
          },
          {
            "id": "constraint:33859:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:31019:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": -15,
            "mode": "vertical",
            "locked": true
          },
          {
            "id": "constraint:34746:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 6,
              "elementId": "element:31019:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 7,
              "elementId": "element:31292:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": 15,
            "mode": "horizontal",
            "locked": true,
            "uiOffset": [
              0,
              76
            ]
          },
          {
            "id": "constraint:35347:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 6,
              "elementId": "element:31019:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 7,
              "elementId": "element:31292:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical",
            "locked": true
          },
          {
            "id": "constraint:35730:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 5,
              "elementId": "element:30616:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "vertical",
            "locked": true
          },
          {
            "id": "constraint:36235:client-mtow1xrr",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 6,
              "elementId": "element:31019:client-mtow1xrr",
              "vertex": "center"
            },
            "distance": 0,
            "mode": "horizontal",
            "locked": true
          },
          {
            "id": "constraint:1627:client-mtqme1g0",
            "type": "radial_dim",
            "elementIndex": 4,
            "elementId": "element:30319:client-mtow1xrr",
            "radius": 3,
            "locked": true,
            "uiOffset": [
              -139,
              -71
            ]
          },
          {
            "id": "constraint:2086:client-mtqme1g0",
            "type": "radial_dim",
            "elementIndex": 5,
            "elementId": "element:30616:client-mtow1xrr",
            "radius": 3,
            "locked": true,
            "uiOffset": [
              106,
              -99
            ]
          },
          {
            "id": "constraint:3131:client-mtqme1g0",
            "type": "radial_dim",
            "elementIndex": 6,
            "elementId": "element:31019:client-mtow1xrr",
            "radius": 3,
            "locked": true,
            "uiOffset": [
              -176,
              -17
            ]
          },
          {
            "id": "constraint:4244:client-mtqme1g0",
            "type": "radial_dim",
            "elementIndex": 7,
            "elementId": "element:31292:client-mtow1xrr",
            "radius": 3,
            "locked": true,
            "uiOffset": [
              79,
              -18
            ]
          },
          {
            "id": "constraint:4259:client-mtr9b4zn",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:26090:client-mtow1xrr",
              "vertex": "position"
            },
            "distance": 7.5,
            "mode": "horizontal"
          },
          {
            "id": "constraint:4794:client-mtr9b4zn",
            "type": "linear_dim",
            "a": {
              "elementIndex": 4,
              "elementId": "element:30319:client-mtow1xrr",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:26090:client-mtow1xrr",
              "vertex": "position"
            },
            "distance": -7.5,
            "mode": "vertical"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:5117:client-mtr9b4zn",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:24832:client-mtow1xrr",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:9436:client-mttd9yh5",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:5117:client-mtr9b4zn",
            "sketchId": "sketch:24832:client-mtow1xrr",
            "loopId": "loop:30320:client-mtow1xrr",
            "side": "end"
          },
          "localOrigin": [
            2.204922591175773e-7,
            7.457461226323403e-8
          ],
          "origin": [
            -7.49999998207368,
            -4.000000000000001,
            7.499999925425388
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            1,
            -6.103461950499387e-33,
            -7.474585141396737e-49
          ],
          "yAxis": [
            -7.474585141396737e-49,
            -1.2246467991473535e-16,
            1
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
            "id": "element:9603:client-mttd9yh5",
            "loopId": "loop:9604:client-mttd9yh5",
            "edgeId": "edge:9605:client-mttd9yh5"
          }
        ],
        "constraints": [
          {
            "id": "constraint:9872:client-mttd9yh5",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:9603:client-mttd9yh5",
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
        "id": "feature:10313:client-mttd9yh5",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:9436:client-mttd9yh5",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:13130:client-mttd9yh5",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "fillet:22768:client-mtow1xrr",
            "family": "fillet_faces",
            "member": 0
          },
          "localOrigin": [
            -0.8268409898187485,
            -2.3028022155813233e-8
          ],
          "origin": [
            2.302802117432386e-8,
            -1.3259056163058899e-15,
            10.826840989818747
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            0,
            -1.2246467991473535e-16,
            1
          ],
          "yAxis": [
            1,
            -5.9953428796796877e-33,
            0
          ]
        },
        "elements": [],
        "constraints": [],
        "patterns": []
      },
      {
        "id": "sketch:14221:client-mttd9yh5",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:5117:client-mtr9b4zn",
            "sketchId": "sketch:24832:client-mtow1xrr",
            "loopId": "loop:30617:client-mtow1xrr",
            "side": "end"
          },
          "localOrigin": [
            -1.7926319095806775e-8,
            7.458961270856435e-8
          ],
          "origin": [
            7.500000017926319,
            -4.000000000000001,
            7.499999925410387
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            1,
            -6.103461950499387e-33,
            -7.474585141396737e-49
          ],
          "yAxis": [
            -7.474585141396737e-49,
            -1.2246467991473535e-16,
            1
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
            "id": "element:14548:client-mttd9yh5",
            "loopId": "loop:14549:client-mttd9yh5",
            "edgeId": "edge:14550:client-mttd9yh5"
          }
        ],
        "constraints": [
          {
            "id": "constraint:14911:client-mttd9yh5",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:14548:client-mttd9yh5",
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
        "id": "feature:15192:client-mttd9yh5",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:14221:client-mttd9yh5",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:15845:client-mttd9yh5",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:5117:client-mtr9b4zn",
            "sketchId": "sketch:24832:client-mtow1xrr",
            "loopId": "loop:31020:client-mtow1xrr",
            "side": "end"
          },
          "localOrigin": [
            2.204922591175773e-7,
            7.460461315389466e-8
          ],
          "origin": [
            -7.49999998207368,
            -3.999999999999999,
            -7.500000074604613
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            1,
            -6.103461950499387e-33,
            -7.474585141396737e-49
          ],
          "yAxis": [
            -7.474585141396737e-49,
            -1.2246467991473535e-16,
            1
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
            "id": "element:16068:client-mttd9yh5",
            "loopId": "loop:16069:client-mttd9yh5",
            "edgeId": "edge:16070:client-mttd9yh5"
          }
        ],
        "constraints": [
          {
            "id": "constraint:16451:client-mttd9yh5",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:16068:client-mttd9yh5",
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
        "id": "feature:16808:client-mttd9yh5",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:15845:client-mttd9yh5",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:17745:client-mttd9yh5",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:5117:client-mtr9b4zn",
            "sketchId": "sketch:24832:client-mtow1xrr",
            "loopId": "loop:31293:client-mtow1xrr",
            "side": "end"
          },
          "localOrigin": [
            -1.7926320872163615e-8,
            7.461961271104656e-8
          ],
          "origin": [
            7.500000017926321,
            -3.999999999999999,
            -7.500000074619613
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            1,
            -6.103461950499387e-33,
            -7.474585141396737e-49
          ],
          "yAxis": [
            -7.474585141396737e-49,
            -1.2246467991473535e-16,
            1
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
            "id": "element:17938:client-mttd9yh5",
            "loopId": "loop:17939:client-mttd9yh5",
            "edgeId": "edge:17940:client-mttd9yh5"
          }
        ],
        "constraints": [
          {
            "id": "constraint:18229:client-mttd9yh5",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:17938:client-mttd9yh5",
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
        "id": "feature:18662:client-mttd9yh5",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:17745:client-mttd9yh5",
        "extent": "dimension",
        "offset": 0,
        "length": 4,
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
