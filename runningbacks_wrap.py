# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 18:39:05 2026

@author: Mike
"""

import afb_utils as afbu
import rb_comparison as rbc
import numpy as np


if __name__ == "__main__":

    test_type = "rush"

    if test_type == "rush":
        test_players = []
        pbps = {}
        model = 'BGM'
        combine_player_seasons = True
        # add a test player generated from a set of guassian distributions
        # components_1 = [[2, 2, 130], [5, 4, 100], [10, 9, 10], [33, 20, 10]]
        # Gen_player_1 = rbc.generate_running_player(components_1)
        # generated_players = (Gen_player_1, 'Generated Player 1')
        # test_players.append(generated_players)
        
        # Groups of players to compare
        
        # players = [('Caden Creel', 2025, 'CFB'), ('Cam Cook', 2025, 'CFB')]
        
        # players = [('Darren Evans', 2008, 'CFB'), ('Tyrod Taylor', 2008, 'CFB')]
        # players = [('Darren Evans', 2008, 'CFB')]
        # players = [('Marcellous Hawkins Jr.',2026,'CFB'),
        #            ('Isaac Brown', 2025, 'CFB','GMM')]
        
        # players = [('Darren Evans', 2008, 'CFB'),('Ryan Williams',2009,'CFB'),
        #            ('Darren Evans', 2010, 'CFB'),('Ryan Williams',2010,'CFB'),
        #            ('David Wilson', 2010, 'CFB'),('David Wilson', 2011, 'CFB'),
        #            ('Marcellous Hawkins Jr.',2026,'CFB'),('Jeffrey Overton Jr.',2026,'CFB')]
        
        # players = [('Darren Evans', 2010, 'CFB'),('Ryan Williams',2010,'CFB'),
        #            ('David Wilson', 2010, 'CFB'),('Marcellous Hawkins Jr.',2026,'CFB'),
        #            ('Jeffrey Overton Jr.',2026,'CFB')]
        
        # players = [('Darren Evans', 2008, 'CFB'),('Ryan Williams', 2009, 'CFB'),
        #            ('David Wilson', 2011, 'CFB')]
        # players = [('S.Barkley', 2025, 'NFL'), ('S.Barkley', 2023, 'NFL'),
        #            ('S.Barkley', 2018, 'NFL')]
        # players = [('S.Barkley', 2025, 'NFL'), ('Darren Evans', 2008, 'CFB'),
        #            ('all', 2018, 'NFL'), ('all', 2018, 'CFB')]
        
        # players = [('Darren Evans', 2010, 'CFB'),('Ryan Williams',2010,'CFB'),
        #            ('David Wilson', 2010, 'CFB'),('Tyrod Taylor', 2010, 'CFB')]
        # players = [('Branden Ore', 2007, 'CFB'),
        #            ('Tyrod Taylor', 2007, 'CFB'),
        #            ('Sean Glennon', 2007, 'CFB'),
        #            ('Kenny Lewis', 2007, 'CFB')]
        # players = [('Roman Hemby', 2025, 'CFB'),
        #            ('Kaelon Black', 2025, 'CFB'),
        #            ('Khobie Martin', 2025, 'CFB'),
        # #            ('Fernando Mendoza', 2025, 'CFB')]
        
        # players = [('Ahmad Hardy',2025,'CFB',model),('Kendrick Raphael',2025,'CFB',model),
        #            ('Caden Creel', 2025, 'CFB',model),('Roman Hemby', 2025, 'CFB',model),
        #            ('Darren Evans', 2010, 'CFB',model),('Ryan Williams',2010,'CFB',model),
        #            ('David Wilson', 2010, 'CFB',model), ('Darren Evans', 2008, 'CFB',model),
        #            ('Ryan Williams',2009,'CFB',model),('Keyjuan Brown',2025,'CFB',model),
        #            ('David Wilson', 2011, 'CFB',model),('Cam Cook', 2026, 'CFB',model),
        #            ('DeSean Bishop', 2026, 'CFB',model),('Jamal Roberts', 2026, 'CFB',model),
        #            ('Dierre Hill Jr.',2026,'CFB',model),('Marcellous Hawkins Jr.',2026,'CFB',model)]
        # players = [('Bryan Ferreira',2026,'CFB',model)]
        # players = [('Ryan Williams',2010,'CFB'),('David Wilson', 2010, 'CFB'),
        #            ('Cam Cook', 2026, 'CFB'),('DeSean Bishop', 2026, 'CFB'),
        #            ('Jamal Roberts', 2026, 'CFB'),('Dierre Hill Jr.',2026,'CFB'),
        #            ('Marcellous Hawkins Jr.',2026,'CFB')]
        
        # players = [('Marcellous Hawkins Jr.',2026,'CFB',model),('Marcellous Hawkins Jr.',2026,'CFB',model),
        #            ('Marcellous Hawkins Jr.',2026,'CFB',model),('Marcellous Hawkins Jr.',2026,'CFB',model),
        #            ('Marcellous Hawkins Jr.',2026,'CFB',model),('Marcellous Hawkins Jr.',2026,'CFB',model),
        #            ('Marcellous Hawkins Jr.',2026,'CFB',model),]
        # players = [('Ryan Williams',2010,'CFB',model)]
        
        # players = [('Dierre Hill Jr.',2026,'CFB'),('Jordon Davison',2026,'CFB')]
        # players = [('Marcellous Hawkins Jr.',2026,'CFB'),('Jeffrey Overton Jr.',2026,'CFB')]
        # players = [('Ahmad Hardy',2025,'CFB'),('Kendrick Raphael',2025,'CFB')]
        # players = [('Kendrick Raphael',2025,'CFB')]
        # players = [('Keyjuan Brown',2025,'CFB'),('Isaac Brown',2025,'CFB'),('all',2025,'CFB')]
        # players = [('all',2023,'CFB'),('all',2024,'CFB'),('all',2025,'CFB')]
        # players = [('D.Achane',2025,'NFL'),('C.McCaffrey',2025,'NFL'),
        #            ('A.Jeanty',2025,'NFL'),('A.Jeanty',2026,'NFL'),
        #            ('C.Skattebo',2026,'NFL'),('B.Robinson',2025,'NFL'),
        #            ('Bi.Robinson',2026,'NFL')]
        # players = [('Jahiem White', 2026, 'CFB'),
        #            ('Dylan Riley', 2026, 'CFB'),
        #            ('DeSean Bishop', 2026, 'CFB'),
        #            ('Cam Cook', 2026, 'CFB'),
        #            ('Torrance Burgess', 2026, 'CFB'),
        #            ('James Jones', 2026, 'CFB')]
        
        # players = [('Cam Cook', 2026, 'CFB'),
        #            ('DeSean Bishop', 2026, 'CFB'),
        #            ('Jamal Roberts', 2026, 'CFB'),
        #            ('Michael Hawkins', 2026, 'CFB'),
        #            ('Cale Hellums', 2026, 'CFB')]
        
        # players = [('Parker Jenkins', 2025, 'CFB'),
        #            ('Kenyon Clay', 2025, 'CFB'),
        #            ('Kewan Lacy', 2025, 'CFB','GMM'),
        #            ('Cam Cook', 2025, 'CFB','BGM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Rashod Dubinion',2025,'CFB')]
        
        # players = [('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM'),
        #            ('Isaac Brown', 2025, 'CFB','GMM')]
        # players = [ ('Ryan Williams',2010,'CFB','BGM'),
        #            ('Ryan Williams',2010,'CFB','GMM')]

        # players = [('K.Faulk',1999,'NFL',model),
        #            ('K.Faulk',2000,'NFL',model),
        #            ('K.Faulk',2001,'NFL',model),
        #            ('K.Faulk',2002,'NFL',model),
        #            ('K.Faulk',2003,'NFL',model),
        #            ('K.Faulk',2004,'NFL',model),
        #            ('K.Faulk',2005,'NFL',model),
        #            ('K.Faulk',2006,'NFL',model),
        #            ('K.Faulk',2007,'NFL',model),
        #            ('K.Faulk',2008,'NFL',model),
        #            ('K.Faulk',2009,'NFL',model),
        #            ('K.Faulk',2010,'NFL',model),
        #            ('K.Faulk',2011,'NFL',model)]

        # players = [
        #            ('T.Brady',2000,'NFL',model),
        #            ('T.Brady',2001,'NFL',model),
        #            ('T.Brady',2002,'NFL',model),
        #            ('T.Brady',2003,'NFL',model),
        #            ('T.Brady',2004,'NFL',model),
        #            ('T.Brady',2005,'NFL',model),
        #            ('T.Brady',2006,'NFL',model),
        #            ('T.Brady',2007,'NFL',model),
        #            ('T.Brady',2008,'NFL',model),
        #            ('T.Brady',2009,'NFL',model),
        #            ('T.Brady',2010,'NFL',model),
        #            ('T.Brady',2011,'NFL',model),
        #            ('T.Brady',2012,'NFL',model),
        #            ('T.Brady',2013,'NFL',model),
        #            ('T.Brady',2014,'NFL',model),
        #            ('T.Brady',2015,'NFL',model),
        #            ('T.Brady',2016,'NFL',model),
        #            ('T.Brady',2017,'NFL',model),
        #            ('T.Brady',2018,'NFL',model),
        #            ('T.Brady',2019,'NFL',model),
        #            ('T.Brady',2020,'NFL',model),
        #            ('T.Brady',2021,'NFL',model),
        #            ('T.Brady',2022,'NFL',model)]

        players = [
                   ('T.Taylor',2011,'NFL',model),
                   ('T.Taylor',2012,'NFL',model),
                   ('T.Taylor',2013,'NFL',model),
                   ('T.Taylor',2014,'NFL',model),
                   ('T.Taylor',2015,'NFL',model),
                   ('T.Taylor',2016,'NFL',model),
                   ('T.Taylor',2017,'NFL',model),
                   ('T.Taylor',2018,'NFL',model),
                   ('T.Taylor',2019,'NFL',model),
                   ('T.Taylor',2020,'NFL',model),
                   ('T.Taylor',2021,'NFL',model),
                   ('T.Taylor',2022,'NFL',model),
                   ('T.Taylor',2023,'NFL',model),
                   ('T.Taylor',2024,'NFL',model),
                   ('T.Taylor',2025,'NFL',model),
                   ('T.Taylor',2026,'NFL',model)]

        # players = [('D.Prescott',2016,'NFL',model),('D.Prescott',2017,'NFL',model),('D.Prescott',2018,'NFL',model),
        #            ('D.Prescott',2019,'NFL',model),('D.Prescott',2020,'NFL',model),('D.Prescott',2021,'NFL',model),
        #            ('D.Prescott',2022,'NFL',model),('D.Prescott',2023,'NFL',model),('D.Prescott',2024,'NFL',model),
        #            ('D.Prescott',2025,'NFL',model),('D.Prescott',2026,'NFL',model)]

        # players = [('D.Henry',2016,'NFL',model),('D.Henry',2017,'NFL',model),('D.Henry',2018,'NFL',model),
        #            ('D.Henry',2019,'NFL',model),('D.Henry',2020,'NFL',model),('D.Henry',2021,'NFL',model),
        #            ('D.Henry',2022,'NFL',model),('D.Henry',2023,'NFL',model),('D.Henry',2024,'NFL',model),
        #            ('D.Henry',2025,'NFL',model),('D.Henry',2026,'NFL',model)]
        
        # players = [('J.Allen',2018,'NFL',model),('J.Allen',2019,'NFL',model),('J.Allen',2020,'NFL',model),('J.Allen',2021,'NFL',model),('J.Allen',2022,'NFL',model),('J.Allen',2023,'NFL',model),('J.Allen',2024,'NFL',model),('J.Allen',2025,'NFL',model),('J.Allen',2026,'NFL',model)]
        # players = [('J.Cook',2022,'NFL',model),('J.Cook',2023,'NFL',model),('J.Cook',2024,'NFL',model),('J.Cook',2025,'NFL',model),('J.Cook',2026,'NFL',model)]
        # players = [('L.Jackson',2018,'NFL',model),('L.Jackson',2019,'NFL',model),('L.Jackson',2020,'NFL',model),('L.Jackson',2021,'NFL',model),('L.Jackson',2022,'NFL',model),('L.Jackson',2023,'NFL',model),('L.Jackson',2024,'NFL',model),('L.Jackson',2025,'NFL',model),('L.Jackson',2026,'NFL',model)]
        # players = [('J.Hurts',2020,'NFL',model),('J.Hurts',2021,'NFL',model),('J.Hurts',2022,'NFL',model),('J.Hurts',2023,'NFL',model),('J.Hurts',2024,'NFL',model),('J.Hurts',2025,'NFL',model),('J.Hurts',2026,'NFL',model)]
        # players = [('J.Williams',2021,'NFL',model),('J.Williams',2022,'NFL',model),('J.Williams',2023,'NFL',model),('J.Williams',2024,'NFL',model),('J.Williams',2025,'NFL',model),('J.Williams',2026,'NFL',model)]


        # fetch the data for real players and append to a list
        for player in players:
            year_leauge = str(player[1]) + player[2]
            if year_leauge not in pbps:
                pbp, pbp_year = afbu.fetch_pbp(player[1], player[2])
                pbps[year_leauge] =  pbp
            else:
                print('data for year ' + str(player[1]) + ' ' + player[2] + ' already fetched')
            
            Z = rbc.player_runs_yrds(player[0], player[1], player[2], pbps[year_leauge])
            if len(player) == 4:
                test_players.append((Z, player[0] + ' ' + str(player[1])+ ' ' +  player[2]+ ' ' + player[3]))
            else:
                test_players.append((Z, player[0] + ' ' + str(player[1])+ ' ' +  player[2]))

        test_player = []
        if combine_player_seasons:
            # TODO combine the seasons, not yet checking if the names are the same
            for n in range(len(test_players)):
                test_player = np.append(test_player,test_players[n][0])
            tet = []
            for a in range(len(test_player)):
                tet.append([test_player[a]])
            
            test_players_test= [(np.asarray(tet), test_players[0][1])]
        else:
            test_players_test = test_players
         
        # add a test player generated from a set of guassian distributions
        # components_1 = [[2, 5, 300],[12, 5, 200]]
        # Gen_player_1 = rbc.generate_running_player(components_1)
        # generated_players = (Gen_player_1, 'Generated Player 1')
        # test_players.append(generated_players)
        
        # components_2 = [[2, 2, 260], [5, 4, 200], [10, 9, 40]]
        # Gen_player_2 = rbc.generate_running_player(components_2)
        # generated_players = (Gen_player_2, 'Generated Player 2')
        # test_players.append(generated_players)
        
        # components_3 = [[5, 7, 500]]
        # Gen_player_3 = rbc.generate_running_player(components_3)
        # generated_players = (Gen_player_3, 'Generated Player 3')
        # test_players.append(generated_players)

        # components_4 = [[2, 2, 260], [10, 9, 220], [33, 20, 20]]
        # Gen_player_4 = rbc.generate_running_player(components_4)
        # generated_players = (Gen_player_4, 'Generated Player 4')
        # test_players.append(generated_players)

        # test_players_test = []
        # components_1 = [[2, 2, 260], [10, 9, 220], [33, 20, 20]]
        # Gen_player_1 = rbc.generate_running_player(components_1)
        # generated_players = (Gen_player_1, 'Generated Player 1')
        # test_players_test.append(generated_players)

    
        # create the graphs for all the selected players and data
        rbc.gmm_yrd_hist_comparision(test_players_test)

    # elif test_type == "pass":
    
    #     test_players = []
    
    #     # Groups of players to compare
    #     players = [('T.Brady', 2006, 'NFL'), ('M.Vick', 2006, 'NFL'), ('all', 2006, 'NFL')]
    
    #     # fetch the data for real players and append to a list
    #     for player in players:
    #         pbp, pbp_year = rbc.fetch_pbp(player[1], player[2])
    #         Z = rbc.player_pass_yrds(player[0], player[1], player[2], pbp)
    #         test_players.append((Z, player[0] + ' ' + str(pbp_year)+ ' ' +  player[2]))
        
    #     # create the graphs for all the selected players and data
    #     rbc.gmm_yrd_hist_comparision(test_players)    

    # elif test_type == "reception":
    
    #     test_players = []
    
    #     # Groups of players to compare
    #     players = [('D.Hopkins', 2024, 'NFL'), ('Makai Lemon', 2025, 'CFB'), ('all', 2006, 'NFL')]
    
    #     # fetch the data for real players and append to a list
    #     for player in players:
    #         pbp, pbp_year = rbc.fetch_pbp(player[1], player[2])
    #         Z = rbc.player_reception_yrds(player[0], player[1], player[2], pbp)
    #         test_players.append((Z, player[0] + ' ' + str(pbp_year)+ ' ' +  player[2]))
        
    #     # create the graphs for all the selected players and data
    #     rbc.gmm_yrd_hist_comparision(test_players)    
