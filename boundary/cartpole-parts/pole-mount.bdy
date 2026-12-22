{
  "format": "boundary",
  "version": 1,
  "documentId": "document:cartpole:pole-mount",
  "savedAt": "2026-12-12T18:39:22.248Z",
  "metadata": {
    "app": "boundary",
    "canonicalState": "loro"
  },
  "snapshot": {
    "version": 4,
    "features": [
      {
        "id": "sketch:63519:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "xy"
        },
        "elements": [
          {
            "kind": "rectangle",
            "p1": [
              -11.697251228501226,
              23.621697040003546
            ],
            "p2": [
              11.852925368550366,
              -9.003186425061424
            ],
            "id": "element:64600:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "edgeIds": [
              "edge:64602:client-mu9xnq87",
              "edge:64603:client-mu9xnq87",
              "edge:64604:client-mu9xnq87",
              "edge:64605:client-mu9xnq87"
            ]
          }
        ],
        "constraints": [
          {
            "id": "constraint:64606:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:64600:client-mu9xnq87",
              "edge": 0
            }
          },
          {
            "id": "constraint:64607:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:64600:client-mu9xnq87",
              "edge": 2
            }
          },
          {
            "id": "constraint:64608:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:64600:client-mu9xnq87",
              "edge": 1
            }
          },
          {
            "id": "constraint:64609:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:64600:client-mu9xnq87",
              "edge": 3
            }
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:65124:client-mu9xnq87",
        "type": "extrude",
        "operation": "add",
        "sketchId": "sketch:63519:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 14,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:66113:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "edgeId": "edge:64603:client-mu9xnq87",
            "member": 0
          },
          "localOrigin": [
            -1.3590444858380124e-7,
            0
          ],
          "origin": [
            11.852925368550366,
            0.005086762899262354,
            5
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
            "kind": "point",
            "position": [
              16.312441868436935,
              9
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
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64603:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64604:client-mu9xnq87",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                11.852925368550366,
                -9.003186425061424,
                14
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:80834:client-mu9xnq87"
          },
          {
            "kind": "circle",
            "center": [
              0.3124418684449339,
              0
            ],
            "radius": 4.05,
            "id": "element:83742:client-mu9xnq87",
            "loopId": "loop:83743:client-mu9xnq87",
            "edgeId": "edge:83744:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              0,
              0
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64603:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:76499:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 1
                  }
                }
              },
              "world": [
                11.852925368550366,
                7.30925544337551,
                5
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:86306:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              0,
              0
            ],
            "construction": true,
            "externalRef": {
              "kind": "point",
              "ref": {
                "role": "edge_center",
                "edge": {
                  "type": "face_pair",
                  "a": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64603:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_generated",
                    "featureId": "feature:76499:client-mu9xnq87",
                    "family": "fallback_faces",
                    "member": 1
                  }
                }
              },
              "world": [
                11.852925368550366,
                7.30925544337551,
                5
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:87607:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:84523:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:83742:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:80834:client-mu9xnq87",
              "vertex": "position"
            },
            "distance": 16,
            "mode": "horizontal",
            "uiOffset": null
          },
          {
            "id": "constraint:88422:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 1,
              "elementId": "element:83742:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": 0,
            "mode": "vertical"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:67362:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:66113:client-mu9xnq87",
        "extent": "through_all",
        "offset": 0,
        "length": 20,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:69005:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "edgeId": "edge:64604:client-mu9xnq87",
            "member": 0
          },
          "localOrigin": [
            7.966812454185401e-8,
            0
          ],
          "origin": [
            0.07783707002456985,
            -9.003186425061424,
            5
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
              11.775088218810547,
              -1.000000000000516
            ],
            "p2": [
              -11.775088218716267,
              0.9999999999982433
            ],
            "id": "element:69946:client-mu9xnq87",
            "loopId": "loop:69947:client-mu9xnq87",
            "edgeIds": [
              "edge:69948:client-mu9xnq87",
              "edge:69949:client-mu9xnq87",
              "edge:69950:client-mu9xnq87",
              "edge:69951:client-mu9xnq87"
            ]
          },
          {
            "kind": "point",
            "position": [
              11.775088218857672,
              2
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
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64604:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64605:client-mu9xnq87",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                -11.697251228501226,
                -9.003186425061424,
                7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:71691:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              -11.77508837819392,
              2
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
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64603:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64604:client-mu9xnq87",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                11.852925368550366,
                -9.003186425061424,
                7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:71962:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:69952:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "edge": 0
            }
          },
          {
            "id": "constraint:69953:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "edge": 2
            }
          },
          {
            "id": "constraint:69954:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "edge": 1
            },
            "uiOffset": [
              61,
              -28
            ]
          },
          {
            "id": "constraint:69955:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "edge": 3
            }
          },
          {
            "id": "constraint:70420:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            }
          },
          {
            "id": "constraint:73169:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:69946:client-mu9xnq87",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:71691:client-mu9xnq87",
              "vertex": "position"
            },
            "distance": 0,
            "mode": "horizontal"
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:76499:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:69005:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 16,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:90995:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "edgeId": "edge:64602:client-mu9xnq87",
            "member": 0
          },
          "localOrigin": [
            -7.966812454185401e-8,
            0
          ],
          "origin": [
            0.07783707002456985,
            23.621697040003546,
            5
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
            "kind": "circle",
            "center": [
              0,
              0
            ],
            "radius": 4.05,
            "id": "element:91360:client-mu9xnq87",
            "loopId": "loop:91361:client-mu9xnq87",
            "edgeId": "edge:91362:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:92025:client-mu9xnq87",
            "type": "coincident",
            "a": {
              "elementIndex": 0,
              "elementId": "element:91360:client-mu9xnq87",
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
        "id": "feature:92082:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:90995:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 25,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:95939:client-mu9xnq87",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_wall",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "edgeId": "edge:64605:client-mu9xnq87",
            "member": 0
          },
          "localOrigin": [
            -1.8433263448969228e-7,
            0
          ],
          "origin": [
            -11.697251228501226,
            7.309255307471061,
            5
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
            "kind": "rectangle",
            "p1": [
              16.312441916696333,
              1.2072473941368032
            ],
            "p2": [
              -8.687558083416198,
              -1.2072473941368032
            ],
            "id": "element:96708:client-mu9xnq87",
            "loopId": "loop:96709:client-mu9xnq87",
            "edgeIds": [
              "edge:96710:client-mu9xnq87",
              "edge:96711:client-mu9xnq87",
              "edge:96712:client-mu9xnq87",
              "edge:96713:client-mu9xnq87"
            ]
          },
          {
            "kind": "point",
            "position": [
              16.31244191686512,
              9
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
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64602:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64605:client-mu9xnq87",
                    "member": 0
                  }
                },
                "end": "end"
              },
              "world": [
                -11.697251228501226,
                23.621697040003546,
                14
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:98839:client-mu9xnq87"
          },
          {
            "kind": "point",
            "position": [
              16.31244191686512,
              2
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
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64602:client-mu9xnq87",
                    "member": 0
                  },
                  "b": {
                    "type": "feature_wall",
                    "featureId": "feature:65124:client-mu9xnq87",
                    "sketchId": "sketch:63519:client-mu9xnq87",
                    "loopId": "loop:64601:client-mu9xnq87",
                    "edgeId": "edge:64605:client-mu9xnq87",
                    "member": 0
                  }
                },
                "t": 0.5
              },
              "world": [
                -11.697251228501226,
                23.621697040003546,
                7
              ],
              "referenceMode": "snapshot"
            },
            "id": "element:99146:client-mu9xnq87"
          }
        ],
        "constraints": [
          {
            "id": "constraint:96714:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "edge": 0
            }
          },
          {
            "id": "constraint:96715:client-mu9xnq87",
            "type": "horizontal",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "edge": 2
            }
          },
          {
            "id": "constraint:96716:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "edge": 1
            }
          },
          {
            "id": "constraint:96717:client-mu9xnq87",
            "type": "vertical",
            "seg": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "edge": 3
            }
          },
          {
            "id": "constraint:97692:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "vertex": "p2"
            },
            "distance": 25,
            "mode": "direct",
            "uiOffset": [
              -4,
              -97
            ]
          },
          {
            "id": "constraint:99979:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "vertex": "p1"
            },
            "b": {
              "elementIndex": 1,
              "elementId": "element:98839:client-mu9xnq87",
              "vertex": "position"
            },
            "distance": 0,
            "mode": "horizontal"
          },
          {
            "id": "constraint:100924:client-mu9xnq87",
            "type": "linear_dim",
            "a": {
              "elementIndex": 0,
              "elementId": "element:96708:client-mu9xnq87",
              "vertex": "center"
            },
            "b": {
              "elementIndex": -1,
              "vertex": "origin"
            },
            "distance": 0,
            "mode": "vertical",
            "uiOffset": [
              0,
              112
            ]
          }
        ],
        "patterns": []
      },
      {
        "id": "feature:101879:client-mu9xnq87",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:95939:client-mu9xnq87",
        "extent": "dimension",
        "offset": 0,
        "length": 16,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:1445:client-mv2js6mf",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "side": "end"
          },
          "localOrigin": [
            -7.966812454185401e-8,
            -1.8433263448969228e-7
          ],
          "origin": [
            0.07783707002456985,
            7.309255307471061,
            10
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
            "kind": "ngon",
            "center": [
              -7,
              -8
            ],
            "radius": 3.1,
            "sides": 6,
            "id": "element:1986:client-mv2js6mf",
            "loopId": "loop:1987:client-mv2js6mf",
            "edgeIds": [
              "edge:1988:client-mv2js6mf",
              "edge:1989:client-mv2js6mf",
              "edge:1990:client-mv2js6mf",
              "edge:1991:client-mv2js6mf",
              "edge:1992:client-mv2js6mf",
              "edge:1993:client-mv2js6mf"
            ]
          },
          {
            "kind": "ngon",
            "center": [
              7,
              -8
            ],
            "radius": 3.1,
            "sides": 6,
            "id": "element:3846:client-mv2js6mf",
            "loopId": "loop:3847:client-mv2js6mf",
            "edgeIds": [
              "edge:3848:client-mv2js6mf",
              "edge:3849:client-mv2js6mf",
              "edge:3850:client-mv2js6mf",
              "edge:3851:client-mv2js6mf",
              "edge:3852:client-mv2js6mf",
              "edge:3853:client-mv2js6mf"
            ]
          },
          {
            "kind": "ngon",
            "center": [
              -7,
              10
            ],
            "radius": 3.1,
            "sides": 6,
            "id": "element:37897:client-mv2js6mf",
            "loopId": "loop:37898:client-mv2js6mf",
            "edgeIds": [
              "edge:37899:client-mv2js6mf",
              "edge:37900:client-mv2js6mf",
              "edge:37901:client-mv2js6mf",
              "edge:37902:client-mv2js6mf",
              "edge:37903:client-mv2js6mf",
              "edge:37904:client-mv2js6mf"
            ]
          }
        ],
        "constraints": [],
        "patterns": [],
        "name": "Captive Nuts Sketch"
      },
      {
        "id": "feature:11069:client-mv2js6mf",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:1445:client-mv2js6mf",
        "extent": "dimension",
        "offset": 0,
        "length": 2,
        "secondLength": 20,
        "taperAngle": 0,
        "secondTaperAngle": 0,
        "reversed": false
      },
      {
        "id": "sketch:29642:client-mv2js6mf",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "side": "start"
          },
          "localOrigin": [
            7.966812454185401e-8,
            -1.8433263448969228e-7
          ],
          "origin": [
            0.07783707002456985,
            7.309255307471061,
            0
          ],
          "normal": [
            0,
            0,
            -1
          ],
          "xAxis": [
            -1,
            0,
            0
          ],
          "yAxis": [
            0,
            1,
            0
          ]
        },
        "elements": [],
        "constraints": [],
        "patterns": []
      },
      {
        "id": "sketch:30849:client-mv2js6mf",
        "type": "sketch",
        "plane": {
          "kind": "face",
          "ref": {
            "type": "feature_cap",
            "featureId": "feature:65124:client-mu9xnq87",
            "sketchId": "sketch:63519:client-mu9xnq87",
            "loopId": "loop:64601:client-mu9xnq87",
            "side": "start"
          },
          "localOrigin": [
            7.966812454185401e-8,
            -1.8433263448969228e-7
          ],
          "origin": [
            0.07783707002456985,
            7.309255307471061,
            0
          ],
          "normal": [
            0,
            0,
            -1
          ],
          "xAxis": [
            -1,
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
              -7,
              -8
            ],
            "radius": 1.6,
            "id": "element:31090:client-mv2js6mf",
            "loopId": "loop:31091:client-mv2js6mf",
            "edgeId": "edge:31092:client-mv2js6mf"
          },
          {
            "kind": "circle",
            "center": [
              7,
              -8
            ],
            "radius": 1.6,
            "id": "element:31321:client-mv2js6mf",
            "loopId": "loop:31322:client-mv2js6mf",
            "edgeId": "edge:31323:client-mv2js6mf"
          },
          {
            "kind": "circle",
            "center": [
              7,
              10
            ],
            "radius": 1.6,
            "id": "element:42273:client-mv2js6mf",
            "loopId": "loop:42274:client-mv2js6mf",
            "edgeId": "edge:42275:client-mv2js6mf"
          }
        ],
        "constraints": [],
        "patterns": []
      },
      {
        "id": "feature:32716:client-mv2js6mf",
        "type": "extrude",
        "operation": "remove",
        "sketchId": "sketch:30849:client-mv2js6mf",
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
