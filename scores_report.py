try:
    with open('scores.txt', 'r') as file:
          c = 0
          line = file.readline()
          while line != '':
              line = line.rstrip().split(',')
              if line[1].isdecimal():
                  line[1] = int(line[1])
                  c+=1
              if line[0] == 'Karim':
                 print(line[1])
              
              line = file.readline()
          print(c)
except FileNotFoundError:
    print('File not found')
    
try:
    with open('scores.txt', 'r') as file:
          line = file.readline()
          res = ''
          while line != '':
              row = line.rstrip().split(',')
              line = file.readline()
              if row == '': #if the line is blank ('\n') after strip it becomes ''
                 continue
              if row[0] == 'Maya':
                  row[1] = 88
                  
              if row[0] != 'Nour' and  isinstance(row[1], (int, str)) :
                  if isinstance(row[1], str) and not row[1].isdecimal():
                     continue
                  else:

                      res += row[0] + ',' + str(row[1]) + '\n'
                      




except FileNotFoundError:
    print('File not found') 


try:
    with open('scores.txt', 'w') as file:
          file.write(res)
          file.close()

except FileNotFoundError:
    print('File not found')          
    
  
try:
    with open('pass.txt', 'w') as file2:
          file = open('scores.txt', 'r')
          for line in file:
              line = line.rstrip().split(',')
              if int(line[1]) >= 60:
                 file2.write(line[0] + '\n')
          file.close()
          file2.close()

except FileNotFoundError:
    print('File not found') 
