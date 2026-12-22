{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:bearing-mount",
  "savedAt": "2026-12-12T18:39:20.932Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:16179:client-mu8n63vh",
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
            0,
            0
          ],
          "origin": [
            -9.814893724233943e-16,
            -1.2246467991473538e-15,
            9.999999999999998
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
            -1,
            6.103461950499387e-33,
            1.3240767400613045e-50
          ],
          "referenceMode": "snapshot",
          "referenceSourceFrame": {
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
          }
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              14.999999996009526,
              25
            ],
            "p2": [
              -35.00000000389048,
              -25
            ],
            "id": "element:16501:client-mu8n63vh",
            "loopId": "loop:16502:client-mu8n63vh",
            "edgeIds": [
              "edge:16503:client-mu8n63vh",
              "edge:16504:client-mu8n63vh",
              "edge:16505:client-mu8n63vh",
              "edge:16506:client-mu8n63vh"
            ]
          },
          {
            "kind": "point",
            "position": [
              -3.790473712683706e-9,
              25
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_wall",
                    "featureId": "extrude:22762:client-mtow1xrr",
                    "sketchId": "sketch:22761:client-mtow1xrr",
                    "loopId": "loop:16311:client-mtokfxft",
                    "edgeId": "edge:16315:client-mtokfxft",
                    "member": 1
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "fillet:22768:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                25,
                -1.2246467986831534e-15,
                9.999999996209525
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:17081:client-mu8n63vh"
          },
          {
            "kind": "point",
            "position": [
              -3.7904701599700275e-9,
              -25
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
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
                    "type": "feature_generated",
                    "featureId": "fillet:22768:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                -25,
                -1.2246467986831538e-15,
                9.999999996209528
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:17294:client-mu8n63vh"
          },
          {
            "kind": "point",
            "position": [
              -35.000000003790475,
              9.814893724233943e-16
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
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
                    "type": "feature_generated",
                    "featureId": "fillet:22768:client-mtow1xrr",
                    "family": "fillet_faces",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                0,
                3.0616169983325823e-15,
                -25.000000003790475
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:17517:client-mu8n63vh"
          }
        ],
        "constraints": [
          {
            "id": "constraint:16507:client-mu8n63vh",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "edge": 0
            }
          },
          {
            "id": "constraint:16508:client-mu8n63vh",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "edge": 2
            }
          },
          {
            "id": "constraint:16509:client-mu8n63vh",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "edge": 1
            }
          },
          {
            "id": "constraint:16510:client-mu8n63vh",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "edge": 3
            }
          },
          {
            "id": "constraint:18178:client-mu8n63vh",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "vertex": "p2"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:17081:client-mu8n63vh",
              "vertex": "position"
            },
            "distance": 0,
            "mode": "vertical",
            "uiOffset": [
              -38,
              0
            ]
          },
          {
            "id": "constraint:18859:client-mu8n63vh",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:17294:client-mu8n63vh",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "vertex": "p3"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:19642:client-mu8n63vh",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "vertex": "p2"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:17517:client-mu8n63vh",
              "vertex": "position"
            },
            "distance": 0,
            "mode": "horizontal"
          },
          {
            "id": "constraint:21069:client-mu8n63vh",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:16501:client-mu8n63vh",
              "vertex": "p2"
            },
            "distance": -50,
            "mode": "horizontal"
          }
        ],
        "patterns": [],
        "name": "Block Sketch"
      },
      {
        "id": "feature:21640:client-mu8n63vh",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:16179:client-mu8n63vh",
        "extent": "dimension",
        "offset": 0,
        "length": 50,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:3801:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:21640:client-mu8n63vh",
            "sketchId": "sketch:16179:client-mu8n63vh",
            "loopId": "loop:16502:client-mu8n63vh",
            "side": "start"
          },
          "localOrigin": [
            -3.94047816598686e-9,
            -2.893169000105338e-57
          ],
          "origin": [
            -9.814893724233943e-16,
            4.825685010442654e-25,
            -3.940476389630021e-9
          ],
          "normal": [
            6.103461950499387e-33,
            1,
            1.2246467991473535e-16
          ],
          "xAxis": [
            0,
            1.2246467991473535e-16,
            -1
          ],
          "yAxis": [
            -1,
            6.103461950499387e-33,
            1.3240767400613045e-50
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -12.500000000001643,
              12.500000000002464
            ],
            "p2": [
              12.500000000001643,
              -12.500000000002464
            ],
            "id": "element:4151:client-mu9xnq87",
            "loopId": "loop:4152:client-mu9xnq87",
            "edgeIds": [
              "edge:4153:client-mu9xnq87",
              "edge:4154:client-mu9xnq87",
              "edge:4155:client-mu9xnq87",
              "edge:4156:client-mu9xnq87"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:4157:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 0
            }
          },
          {
            "id": "constraint:4158:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 2
            }
          },
          {
            "id": "constraint:4159:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 1
            }
          },
          {
            "id": "constraint:4160:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 3
            }
          },
          {
            "id": "constraint:5397:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          },
          {
            "id": "constraint:5708:client-mu9xnq87",
            "type": "equal",
            "a": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 0
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "edge": 1
            }
          },
          {
            "id": "constraint:6067:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:4151:client-mu9xnq87",
              "vertex": "p2"
            },
            "distance": 25,
            "mode": "direct"
          }
        ],
        "patterns": [],
        "name": "Angle Sensor Clearance"
      },
      {
        "id": "feature:6502:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:3801:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:26356:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:21640:client-mu8n63vh",
            "sketchId": "sketch:16179:client-mu8n63vh",
            "loopId": "loop:16502:client-mu8n63vh",
            "side": "end"
          },
          "localOrigin": [
            3.940481718700539e-9,
            5.217500188368176e-59
          ],
          "origin": [
            -9.814893724233947e-16,
            -50,
            -3.940482512864017e-9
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
            -1,
            6.103461950499387e-33,
            1.3240767400613045e-50
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 10.95,
            "id": "element:26954:client-mu9xnq87",
            "loopId": "loop:26955:client-mu9xnq87",
            "edgeId": "edge:26956:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:28013:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:26954:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": [],
        "name": "Top Bearing Gap"
      },
      {
        "id": "feature:28674:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:26356:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 7,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:33328:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:21640:client-mu8n63vh",
            "sketchId": "sketch:16179:client-mu8n63vh",
            "loopId": "loop:16502:client-mu8n63vh",
            "side": "end"
          },
          "localOrigin": [
            3.940481718700539e-9,
            5.217500188368176e-59
          ],
          "origin": [
            -9.814893724233947e-16,
            -50,
            -3.940482512864017e-9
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
            -1,
            6.103461950499387e-33,
            1.3240767400613045e-50
          ]
        },
        "elements": [
          {
            "kind": "point",
            "position": [
              -15.160013558141758,
              15.000002860980713
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:21640:client-mu8n63vh",
                    "sketchId": "sketch:16179:client-mu8n63vh",
                    "loopId": "loop:16502:client-mu8n63vh",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:28674:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 1
                  }
                }
              },
              "world": [
                -15.000002860980715,
                -50,
                -15.160013558141758
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:33572:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              15.935165506520311,
              15.014834435895581
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:21640:client-mu8n63vh",
                    "sketchId": "sketch:16179:client-mu8n63vh",
                    "loopId": "loop:16502:client-mu8n63vh",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:28674:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 0
                  }
                }
              },
              "world": [
                -15.014834435895583,
                -50,
                15.935165506520311
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:33897:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              -15.160000399353903,
              -14.999999572933136
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:21640:client-mu8n63vh",
                    "sketchId": "sketch:16179:client-mu8n63vh",
                    "loopId": "loop:16502:client-mu8n63vh",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:28674:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 3
                  }
                }
              },
              "world": [
                14.999999572933135,
                -50,
                -15.160000399353903
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:34206:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              15.95000022404732,
              -14.999999254166685
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_cap",
                    "featureId": "feature:21640:client-mu8n63vh",
                    "sketchId": "sketch:16179:client-mu8n63vh",
                    "loopId": "loop:16502:client-mu8n63vh",
                    "side": "end"
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:28674:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 2
                  }
                }
              },
              "world": [
                14.999999254166683,
                -50,
                15.95000022404732
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:34503:client-mu9xnq87"
          },
          {
            "kind": "circle",
            "center": [
              -15.160013558141758,
              15.000002860980713
            ],
            "radius": 4,
            "id": "element:35050:client-mu9xnq87",
            "loopId": "loop:35051:client-mu9xnq87",
            "edgeId": "edge:35052:client-mu9xnq87"
          },
          {
            "kind": "circle",
            "center": [
              15.935165506520311,
              15.014834435895581
            ],
            "radius": 4,
            "id": "element:35357:client-mu9xnq87",
            "loopId": "loop:35358:client-mu9xnq87",
            "edgeId": "edge:35359:client-mu9xnq87"
          },
          {
            "kind": "circle",
            "center": [
              -15.160000399353903,
              -14.999999572933136
            ],
            "radius": 4,
            "id": "element:35604:client-mu9xnq87",
            "loopId": "loop:35605:client-mu9xnq87",
            "edgeId": "edge:35606:client-mu9xnq87"
          },
          {
            "kind": "circle",
            "center": [
              15.95000022404732,
              -14.999999254166685
            ],
            "radius": 4,
            "id": "element:36635:client-mu9xnq87",
            "loopId": "loop:36636:client-mu9xnq87",
            "edgeId": "edge:36637:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:37174:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 7,
              "elementId": "element:36635:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:34503:client-mu9xnq87",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:37691:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 5,
              "elementId": "element:35357:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:33897:client-mu9xnq87",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:38238:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 4,
              "elementId": "element:35050:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:33572:client-mu9xnq87",
              "vertex": "position"
            }
          },
          {
            "id": "constraint:39343:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 6,
              "elementId": "element:35604:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:34206:client-mu9xnq87",
              "vertex": "position"
            }
          }
        ],
        "patterns": [],
        "name": "M4 Head Clearance"
      },
      {
        "id": "feature:40366:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:33328:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 25,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:44156:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:6502:client-mu9xnq87",
            "sketchId": "sketch:3801:client-mu9xnq87",
            "loopId": "loop:4152:client-mu9xnq87",
            "side": "end"
          },
          "localOrigin": [
            -1.7763568394002505e-15,
            1.7763568394002505e-15
          ],
          "origin": [
            -9.814893724233945e-16,
            -25,
            -1.285260158468133e-15
          ],
          "normal": [
            -6.103461950499387e-33,
            -1,
            -1.2246467991473535e-16
          ],
          "xAxis": [
            0,
            1.2246467991473535e-16,
            -1
          ],
          "yAxis": [
            1,
            -6.103461950499387e-33,
            -1.3240767400613045e-50
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 10.95,
            "id": "element:44410:client-mu9xnq87",
            "loopId": "loop:44411:client-mu9xnq87",
            "edgeId": "edge:44412:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:44885:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:44410:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          }
        ],
        "patterns": [],
        "name": "Inside Bearing Gap"
      },
      {
        "id": "feature:45658:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:44156:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 7,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "feature:54002:client-mu9xnq87",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16503:client-mu8n63vh",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16504:client-mu8n63vh",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:54684:client-mu9xnq87",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16504:client-mu8n63vh",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16505:client-mu8n63vh",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:55248:client-mu9xnq87",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16505:client-mu8n63vh",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16506:client-mu8n63vh",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "feature:55790:client-mu9xnq87",
        "type": "fillet",
        "radius": 6,
        "edgeRefs": [
          {
            "type": "face_pair",
            "a": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16503:client-mu8n63vh",
              "member": 0
            },
            "b": {
              "type": "feature_wall",
              "featureId": "feature:21640:client-mu8n63vh",
              "sketchId": "sketch:16179:client-mu8n63vh",
              "loopId": "loop:16502:client-mu8n63vh",
              "edgeId": "edge:16506:client-mu8n63vh",
              "member": 0
            }
          }
        ]
      },
      {
        "id": "sketch:7898:client-muk46f2s",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:55790:client-mu9xnq87",
            "family": "fillet_faces",
            "member": 0
          },
          "localOrigin": [
            -5.061145966831087e-57,
            5.2759823176984355e-9
          ],
          "origin": [
            9.312867259965092e-16,
            6.4612125485424275e-25,
            -5.275981487779979e-9
          ],
          "normal": [
            7.833118195687461e-33,
            1,
            1.2246467991473537e-16
          ],
          "xAxis": [
            -1,
            7.833118195687461e-33,
            0
          ],
          "yAxis": [
            -9.592803125691544e-49,
            -1.2246467991473537e-16,
            1
          ]
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -4.577806657401677,
              -12.500000000001641
            ],
            "p2": [
              4.577806657401677,
              -25.000000003890477
            ],
            "id": "element:8652:client-muk46f2s",
            "loopId": "loop:8653:client-muk46f2s",
            "edgeIds": [
              "edge:8654:client-muk46f2s",
              "edge:8655:client-muk46f2s",
              "edge:8656:client-muk46f2s",
              "edge:8657:client-muk46f2s"
            ]
          },
          {
            "kind": "point",
            "position": [
              -12.50000000000246,
              -12.500000000001641
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "vertex",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_generated",
                    "featureId": "feature:55790:client-mu9xnq87",
                    "family": "fillet_faces",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:6502:client-mu9xnq87",
                    "sketchId": "sketch:3801:client-mu9xnq87",
                    "loopId": "loop:4152:client-mu9xnq87",
                    "edgeId": "edge:4154:client-mu9xnq87",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                12.500000000002462,
                1.530808498934392e-15,
                -12.500000000001641
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:9490:client-muk46f2s"
          },
          {
            "kind": "point",
            "position": [
              9.312867259965092e-16,
              -25.000000003890477
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_param",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_wall",
                    "featureId": "feature:21640:client-mu8n63vh",
                    "sketchId": "sketch:16179:client-mu8n63vh",
                    "loopId": "loop:16502:client-mu8n63vh",
                    "edgeId": "edge:16504:client-mu8n63vh",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:55790:client-mu9xnq87",
                    "family": "fillet_faces",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                0,
                3.0616169983448294e-15,
                -25.000000003890477
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:10065:client-muk46f2s"
          }
        ],
        "constraints": [
          {
            "id": "constraint:8658:client-muk46f2s",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "edge": 0
            }
          },
          {
            "id": "constraint:8659:client-muk46f2s",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "edge": 2
            }
          },
          {
            "id": "constraint:8660:client-muk46f2s",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "edge": 1
            }
          },
          {
            "id": "constraint:8661:client-muk46f2s",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "edge": 3
            }
          },
          {
            "id": "constraint:10986:client-muk46f2s",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:9490:client-muk46f2s",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "vertex": "p1"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:11537:client-muk46f2s",
            "type": "linear_dim",
            "a": {
              "elementIndex": 2,
              "elementId": "element:10065:client-muk46f2s",
              "vertex": "position"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "vertex": "p4"
            },
            "distance": 0,
            "mode": "vertical"
          },
          {
            "id": "constraint:12990:client-muk46f2s",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:8652:client-muk46f2s",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": 0,
            "mode": "horizontal"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:13389:client-muk46f2s",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:7898:client-muk46f2s",
        "extent": "dimension",
        "offset": 0,
        "length": 10,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:3781:client-mukabn3q",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_generated",
            "featureId": "feature:55790:client-mu9xnq87",
            "family": "fillet_faces",
            "member": 0
          },
          "localOrigin": [
            -5.061145966831087e-57,
            5.2759823176984355e-9
          ],
          "origin": [
            9.312867259965092e-16,
            6.4612125485424275e-25,
            -5.275981487779979e-9
          ],
          "normal": [
            7.833118195687461e-33,
            1,
            1.2246467991473537e-16
          ],
          "xAxis": [
            -1,
            7.833118195687461e-33,
            0
          ],
          "yAxis": [
            -9.592803125691544e-49,
            -1.2246467991473537e-16,
            1
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              -15,
              15.949999999968098
            ],
            "radius": 3,
            "id": "element:5527:client-mukabn3q",
            "loopId": "loop:5528:client-mukabn3q",
            "edgeId": "edge:5529:client-mukabn3q"
          },
          {
            "kind": "circle",
            "center": [
              15,
              15.95
            ],
            "radius": 3,
            "id": "element:7465:client-mukabn3q",
            "loopId": "loop:7466:client-mukabn3q",
            "edgeId": "edge:7467:client-mukabn3q"
          },
          {
            "kind": "circle",
            "center": [
              -15,
              -15.16
            ],
            "radius": 3,
            "id": "element:7848:client-mukabn3q",
            "loopId": "loop:7849:client-mukabn3q",
            "edgeId": "edge:7850:client-mukabn3q"
          },
          {
            "kind": "circle",
            "center": [
              15,
              -15.16
            ],
            "radius": 3,
            "id": "element:8981:client-mukabn3q",
            "loopId": "loop:8982:client-mukabn3q",
            "edgeId": "edge:8983:client-mukabn3q"
          }
        ],
        "constraints": [
          {
            "id": "constraint:26214:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:5527:client-mukabn3q",
              "vertex": "center"
            },
            "distance": -15,
            "mode": "horizontal"
          },
          {
            "id": "constraint:27051:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:7465:client-mukabn3q",
              "vertex": "center"
            },
            "distance": 15,
            "mode": "horizontal"
          },
          {
            "id": "constraint:27602:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:7848:client-mukabn3q",
              "vertex": "center"
            },
            "distance": -15,
            "mode": "horizontal"
          },
          {
            "id": "constraint:28127:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:8981:client-mukabn3q",
              "vertex": "center"
            },
            "distance": 15,
            "mode": "horizontal"
          },
          {
            "id": "constraint:29535:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 3,
              "elementId": "element:8981:client-mukabn3q",
              "vertex": "center"
            },
            "distance": -15.16,
            "mode": "vertical"
          },
          {
            "id": "constraint:30048:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 2,
              "elementId": "element:7848:client-mukabn3q",
              "vertex": "center"
            },
            "distance": -15.16,
            "mode": "vertical"
          },
          {
            "id": "constraint:30769:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:5527:client-mukabn3q",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": -15.95,
            "mode": "vertical"
          },
          {
            "id": "constraint:31384:client-mukabn3q",
            "type": "linear_dim",
            "a": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:7465:client-mukabn3q",
              "vertex": "center"
            },
            "distance": 15.95,
            "mode": "vertical"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:11704:client-mukabn3q",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:3781:client-mukabn3q",
        "extent": "through_all",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:34687:client-mukabn3q",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:28674:client-mu9xnq87",
            "sketchId": "sketch:26356:client-mu9xnq87",
            "loopId": "loop:26955:client-mu9xnq87",
            "side": "end"
          },
          "localOrigin": [
            0,
            1.7763568394002505e-15
          ],
          "origin": [
            -9.814893724233947e-16,
            -43,
            6.30892818573974e-17
          ],
          "normal": [
            6.103461950499387e-33,
            1,
            1.2246467991473535e-16
          ],
          "xAxis": [
            0,
            -1.2246467991473535e-16,
            1
          ],
          "yAxis": [
            1,
            -6.103461950499387e-33,
            -1.3240767400613045e-50
          ]
        },
        "elements": [
          {
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 5,
            "id": "element:35075:client-mukabn3q",
            "loopId": "loop:35076:client-mukabn3q",
            "edgeId": "edge:35077:client-mukabn3q"
          }
        ],
        "constraints": [
          {
            "id": "constraint:36044:client-mukabn3q",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:35075:client-mukabn3q",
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
        "id": "feature:36395:client-mukabn3q",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:34687:client-mukabn3q",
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
