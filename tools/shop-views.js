// Eye position in CAD axes, Z up. Look over tall components into the board.
export function boardView(id) {
  switch (id) {
    case 'boost-150w':
      return [6, -3, 11]
    case 'heatbed-mosfet':
      return [4, -7, 8]
    case 'pi-zero-w':
    case 'pi4-4gb':
    case 'pi4-8gb':
      return [4, -6, 9]
  }
}
