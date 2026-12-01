#!/usr/bin/env python3

from picture import Picture

class SeamCarver(Picture):
    ## TO-DO: fill in the methods below

    def _transpose(self):
        w, h = self.width(), self.height()
        transposed = {(j, i): self[i, j] for i in range(w) for j in range(h)}
        self.clear()
        self.update(transposed)
        self._width, self._height = h, w
        
    def energy(self, i: int, j: int) -> float:
        height = self.height()
        width = self.width()

        if i < 0 or i >= width or j < 0 or j >= height:
            raise IndexError
        
        ibefore = self[(i + width - 1)%width, j]
        ifinal = self[(i + width + 1)%width, j]

        dx2 = (ibefore[0] - ifinal[0])**2 + (ibefore[1] - ifinal[1])**2 + (ibefore[2] - ifinal[2])**2

        jbefore = self[i, (j + height - 1)%height]
        jfinal = self[i, (j + height + 1)%height]
        
        dy2 = (jbefore[0] - jfinal[0])**2 + (jbefore[1] - jfinal[1])**2 + (jbefore[2] - jfinal[2])**2
        
        return float((dx2 + dy2)**0.5)

    def find_vertical_seam(self) -> list[int]:
        height = self.height()
        width = self.width()
        pixel_energy = [[self.energy(i, j) for i in range(width)] for j in range(height)]

        for j in range(1, height):
            for i in range(width):
                pixel_energy[j][i] += min(pixel_energy[j - 1][max(0, i - 1) : min(width, i + 2)])
        
        current_pixel = pixel_energy[height - 1].index(min(pixel_energy[height-1][:]))

        vertical_seam = [0 for i in range(height)]
        vertical_seam[height - 1] = current_pixel

        for j in range(height - 2, -1, -1):
            current_pixel = pixel_energy[j].index(min(pixel_energy[j][max(0, current_pixel - 1):min(width, current_pixel + 2)]), max(0, current_pixel - 1), min(width - 1, current_pixel + 1) + 1)
            vertical_seam[j] = current_pixel

        return vertical_seam

    def find_horizontal_seam(self) -> list[int]:
        '''
        Return a sequence of indices representing the lowest-energy
        horizontal seam

        Milestone 3 (pytest -m m3)
        '''
        width = self.height()
        height = self.width()
        pixel_energy = [[self.energy(j, i) for i in range(width)] for j in range(height)]

        for j in range(1, height):
            for i in range(width):
                pixel_energy[j][i] += min(pixel_energy[j - 1][max(0, i - 1) : min(width, i + 2)])
        
        current_pixel = pixel_energy[height - 1].index(min(pixel_energy[height-1][:]))

        horizontal_seam = [0 for i in range(height)]
        horizontal_seam[height - 1] = current_pixel

        for j in range(height - 2, -1, -1):
            current_pixel = pixel_energy[j].index(min(pixel_energy[j][max(0, current_pixel - 1):min(width, current_pixel + 2)]), max(0, current_pixel - 1), min(width - 1, current_pixel + 1) + 1)
            horizontal_seam[j] = current_pixel

        return horizontal_seam

    def remove_vertical_seam(self, seam: list[int]):
        '''
        Remove a vertical seam from the picture

        Milestone 4 (pytest -m m4)
        '''
        width = self.width()
        height = self.height()

        if width == 1 or len(seam) != height:
            raise SeamError

        for j in range(height):
            if seam[j] < 0 or seam[j] >= width:
                raise SeamError
            if j > 0 and abs(seam[j] - seam[j - 1]) > 1:
                raise SeamError

        for j in range(height):
            for i in range(seam[j], width - 1):
                self[i, j] = self[i + 1, j]
            del self[width - 1, j]  # remove the leftover pixel in the old last column

        self._width -= 1

    def remove_horizontal_seam(self, seam: list[int]):
        '''
        Remove a horizontal seam from the picture

        Milestone 5 (pytest -m m5)
        '''
        
        self._transpose()
        try:
            self.remove_vertical_seam(seam)
        finally:
            self._transpose()

class SeamError(Exception):
    pass
